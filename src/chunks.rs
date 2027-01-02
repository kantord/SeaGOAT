//! Splits files into chunks, the pieces of text that are embedded. Every
//! non-blank line is in at most one chunk, and a chunk covers whole lines.
//!
//! Chunk IDs contain the text, so any change to the output embeds the affected
//! files of every existing index again.

use std::ops::Range;

use sha2::{Digest, Sha256};

use crate::isalnum_table::ISALNUM_RANGES;

/// Chosen by measuring search quality on Python, Rust and JavaScript projects:
/// longer chunks mix several topics, shorter ones lack context.
const MAX_CHUNK_LINES: usize = 12;
/// Only the last chunk of a file can be shorter, apart from its blank lines.
const MIN_CHUNK_LINES: usize = 4;
const TAB_WIDTH: usize = 4;
const MAX_LINE_LENGTH: usize = 100;
const MIN_ALPHANUMERIC_CHARACTERS: usize = 4;

pub fn is_alnum(character: char) -> bool {
    let code_point = character as u32;
    ISALNUM_RANGES
        .binary_search_by(|&(first, last)| {
            if last < code_point {
                std::cmp::Ordering::Less
            } else if first > code_point {
                std::cmp::Ordering::Greater
            } else {
                std::cmp::Ordering::Equal
            }
        })
        .is_ok()
}

fn has_relevant_data(line: &str) -> bool {
    line.chars()
        .filter(|&character| is_alnum(character))
        .nth(MIN_ALPHANUMERIC_CHARACTERS - 1)
        .is_some()
}

fn is_blank(line: &str) -> bool {
    line.trim().is_empty()
}

fn indentation(line: &str) -> usize {
    line.chars()
        .take_while(|character| character.is_whitespace())
        .map(|character| if character == '\t' { TAB_WIDTH } else { 1 })
        .sum()
}

/// How bad it would be to start a chunk at `lines[index]`; lower is better.
///
/// The least indented line is usually where something new starts, such as a
/// function. A blank line before it counts as one level of indentation. A
/// closing bracket belongs to what is above it.
fn cut_penalty(lines: &[String], index: usize) -> (bool, bool, usize) {
    let line = &lines[index];
    let level = indentation(line);
    let after_blank = is_blank(&lines[index - 1]);
    (
        is_blank(line),
        line.trim_start().starts_with([')', ']', '}']),
        if after_blank {
            level
        } else {
            level + TAB_WIDTH
        },
    )
}

/// Where the chunk that starts at `start` ends (exclusive). Equally good cuts
/// go to the last one, which makes fewer chunks.
fn chunk_end(lines: &[String], start: usize) -> usize {
    if lines.len() - start <= MAX_CHUNK_LINES {
        return lines.len();
    }
    (start + MIN_CHUNK_LINES..=start + MAX_CHUNK_LINES)
        .rev()
        .min_by_key(|&index| cut_penalty(lines, index))
        .expect("the range is never empty")
}

/// The ranges of line indexes (end exclusive) that the chunks cover, without
/// blank lines at either end.
fn chunk_ranges(lines: &[String]) -> Vec<Range<usize>> {
    let mut ranges = Vec::new();
    let mut next = 0;
    while let Some(blank_lines) = lines[next..].iter().position(|line| !is_blank(line)) {
        let start = next + blank_lines;
        next = chunk_end(lines, start);
        let end = (start..next)
            .rev()
            .find(|&index| !is_blank(&lines[index]))
            .expect("the first line is not blank")
            + 1;
        ranges.push(start..end);
    }
    ranges
}

fn format_chunk(lines: &[String], metadata: &str) -> String {
    let truncated: Vec<String> = lines
        .iter()
        .map(|line| line.chars().take(MAX_LINE_LENGTH).collect())
        .collect();
    truncated.join("\n") + metadata
}

fn chunk_id(path: &str, object_id: &str, first_line: usize, chunk: &str) -> String {
    let text = format!(
        "\n        Path: {path}\n        Object ID: {object_id}\n        First line: {first_line}\n        Chunk: {chunk}\n        "
    );
    Sha256::digest(text.as_bytes())
        .iter()
        .map(|byte| format!("{byte:02x}"))
        .collect()
}

/// Returns `(first_line, last_line, chunk, chunk_id)` tuples; lines are 1-based.
pub fn get_chunks(
    path: &str,
    object_id: &str,
    lines: &[String],
    metadata: &str,
) -> Vec<(usize, usize, String, String)> {
    chunk_ranges(lines)
        .into_iter()
        .filter(|range| {
            lines[range.clone()]
                .iter()
                .any(|line| has_relevant_data(line))
        })
        .map(|range| {
            let (first_line, last_line) = (range.start + 1, range.end);
            let chunk = format_chunk(&lines[range], metadata);
            let id = chunk_id(path, object_id, first_line, &chunk);
            (first_line, last_line, chunk, id)
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn needs_four_alphanumeric_characters() {
        assert!(!has_relevant_data("a b c"));
        assert!(has_relevant_data("a b c d"));
    }

    #[test]
    fn combining_marks_are_not_alphanumeric() {
        // U+0903 DEVANAGARI SIGN VISARGA: Rust counts it as alphabetic,
        // Python's str.isalnum() does not.
        assert!(!is_alnum('\u{0903}'));
        assert!('\u{0903}'.is_alphanumeric());
    }

    fn to_lines(text: &str) -> Vec<String> {
        text.lines().map(str::to_string).collect()
    }

    #[test]
    fn short_file_is_one_chunk_without_outer_blank_lines() {
        let lines = to_lines("\n\nfirst\n\nlast\n\n");
        assert_eq!(chunk_ranges(&lines), vec![2..5]);
    }

    #[test]
    fn cuts_where_the_next_function_starts() {
        let lines = to_lines(
            "def one():\n    a = 1\n    b = 2\n\n    c = 3\n    return c\n\n\n\
             def two():\n    a = 1\n    b = 2\n\n    c = 3\n    return c",
        );
        assert_eq!(chunk_ranges(&lines), [0..6, 8..14]);
    }

    #[test]
    fn closing_brackets_stay_with_what_they_close() {
        let mut lines = to_lines("fn one() {");
        lines.extend((0..9).map(|number| format!("    step({number});")));
        lines.extend(to_lines("}\nfn two() {\n    step(1);\n}"));
        assert_eq!(chunk_ranges(&lines), [0..11, 11..14]);
    }

    #[test]
    fn lines_without_a_natural_break_make_the_longest_chunks() {
        let lines: Vec<String> = (0..30).map(|number| format!("line {number}")).collect();
        assert_eq!(chunk_ranges(&lines), [0..12, 12..24, 24..30]);
    }

    #[test]
    fn chunks_without_relevant_data_are_left_out() {
        assert!(get_chunks("a.py", "abc", &to_lines("}\n\n)"), "").is_empty());
    }
}
