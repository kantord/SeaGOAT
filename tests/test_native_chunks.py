import sys
import unicodedata

import pytest

from seagoat import _native

METADATA = "###\n    Filename: a.py\n"

TRICKY_FILES = [
    [],
    [""],
    ["abc"],
    ["abcd"],
    ["a b c d", "", "}", "x"],
    ["    return x", "}", "", "", "", "", "", "", "def foo(bar):", "    pass"],
    # longer than 100 characters, multi-byte: truncation counts code points
    ["á" * 150, "😀" * 120 + "abcd", "中文字符" * 40],
    # combining marks are not alphanumeric
    ["ःःःः", "कःाी", "áb́ć"],
    ["\t\x0b\x0c\r", "line with trailing spaces    "],
    [f"line {number}" for number in range(40)],
    ["first line", *[""] * 30, "last line", *[""] * 30],
    ["def one():", *["    one()"] * 9, "", "", "def two():", *["\ttwo()"] * 30],
]


@pytest.mark.parametrize("lines", TRICKY_FILES)
def test_chunks_cover_every_line_with_relevant_data_once(lines):
    chunks = _native.get_chunks("a.py", "0123abc", lines, METADATA)

    covered = []
    for first_line, last_line, chunk, _ in chunks:
        assert 1 <= last_line - first_line + 1 <= 12
        chunk_lines = lines[first_line - 1 : last_line]
        assert chunk_lines[0].strip() and chunk_lines[-1].strip()
        assert chunk == "\n".join(line[:100] for line in chunk_lines) + METADATA
        covered += range(first_line, last_line + 1)

    assert covered == sorted(set(covered))
    assert covered or not any(_has_relevant_data(line) for line in lines)
    for number, line in enumerate(lines, start=1):
        assert number in covered or not _has_relevant_data(line)


def _has_relevant_data(line):
    return sum(character.isalnum() for character in line) >= 4


def test_chunk_ids_depend_on_path_version_position_and_text():
    def ids(path="a.py", object_id="0123abc", lines=("some text",)):
        chunks = _native.get_chunks(path, object_id, list(lines), METADATA)
        return {chunk_id for *_, chunk_id in chunks}

    variants = [
        ids(),
        ids(path="b.py"),
        ids(object_id="4567def"),
        ids(lines=("", "some text")),
        ids(lines=("other text",)),
    ]

    assert ids() == ids()
    assert len(set.union(*variants)) == len(variants)


@pytest.mark.skipif(
    unicodedata.unidata_version != _native.UNICODE_VERSION,
    reason="isalnum table was generated for a different Unicode version",
)
def test_is_alnum_matches_python_for_every_code_point():
    mismatches = [
        hex(code_point)
        for code_point in range(sys.maxunicode + 1)
        if not 0xD800 <= code_point <= 0xDFFF
        and _native.is_alnum(chr(code_point)) != chr(code_point).isalnum()
    ]

    assert mismatches == []
