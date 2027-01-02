from pathlib import Path

import pytest

from seagoat.gitfile import GitFile
from seagoat.repository import Repository


@pytest.fixture
def repo_folder(repo):
    with open(Path(repo.working_dir) / "hello.md", "w", encoding="utf-8") as hello_file:
        hello_file.write("Hello world!")
    yield Path(repo.working_dir)


def test_file_metadata_has_the_path_but_not_the_commit_messages(repo_folder):
    my_file = GitFile(
        None,
        "hello.md",
        repo_folder / "hello.md",
        "4eb3bd99c328ed9fdc4eeed781af39f19378fae7",
        0.5,
        ["First commit", "Second commit"],
    )

    assert my_file.get_metadata() == "###\n    Filename: hello.md\n"


def test_chunks_start_where_the_code_has_a_natural_break(repo):
    repo.add_file_change_commit(
        file_name="example.py",
        contents="""import os


def first():
    a = 1
    b = 2

    c = 3
    return a + b + c


def second():
    a = 1

    return a
""",
        commit_message=".",
    )
    repository = Repository(repo.working_dir)
    repository.analyze_files()

    chunks = repository.get_file("example.py").get_chunks()

    assert [(chunk.first_line, chunk.last_line) for chunk in chunks] == [
        (1, 9),
        (12, 15),
    ]
    assert chunks[1].chunk == (
        "def second():\n    a = 1\n\n    return a###\n    Filename: example.py\n"
    )


def test_file_lines_are_read_once_per_git_object(repo, mocker):
    # Every query builds new GitFile objects for the same files
    repo.add_file_change_commit(
        file_name="cached.py", contents="a = 1\nb = 2\n", commit_message="."
    )
    repository = Repository(repo.working_dir)
    repository.analyze_files()
    read_blob = mocker.spy(repository, "get_blob_data")

    first = repository.get_file("cached.py").lines
    second = repository.get_file("cached.py").lines

    assert first == second == {1: "a = 1", 2: "b = 2"}
    assert read_blob.call_count == 1


def test_a_new_version_of_a_file_has_its_new_lines(repo):
    repo.add_file_change_commit(
        file_name="changed.py", contents="old = 1\n", commit_message="."
    )
    repository = Repository(repo.working_dir)
    repository.analyze_files()
    assert repository.get_file("changed.py").lines == {1: "old = 1"}

    repo.add_file_change_commit(
        file_name="changed.py", contents="new = 2\n", commit_message="."
    )
    repository.analyze_files()

    assert repository.get_file("changed.py").lines == {1: "new = 2"}
