"""Fake embeddings, and direct access to a project's stored vector index."""

import sqlite3
from contextlib import closing
from pathlib import Path
from types import SimpleNamespace

from seagoat.cache import Cache
from seagoat.vector_store import Chunk


def make_chunk(
    chunk_id,
    text,
    lines=(3, 3),
    path="recipes.txt",
    object_id="deadbeef",
):
    return SimpleNamespace(
        chunk_id=chunk_id,
        chunk=text,
        first_line=lines[0],
        last_line=lines[1],
        path=path,
        object_id=object_id,
    )


class DeterministicEmbeddingFunction:
    """Deterministic fake embeddings; the value depends only on the input."""

    def __init__(self):
        self.calls = []

    def index_identity(self):
        return "fake"

    def __call__(self, input):  # pylint: disable=redefined-builtin
        self.calls.append(list(input))
        return [[float(len(text)), 0.5, -1.0] for text in input]


class SwitchableEmbeddingFunction(DeterministicEmbeddingFunction):
    """Embedding function that can be switched to failing."""

    def __init__(self):
        super().__init__()
        self.fail = False

    def __call__(self, input):  # pylint: disable=redefined-builtin
        vectors = super().__call__(input)
        if self.fail:
            raise RuntimeError("model exploded")
        return vectors


def _connect(repo_path):
    folder = Cache("vectors", Path(repo_path), {}).get_cache_folder()
    (path,) = folder.glob("vectors-*.sqlite3")
    return closing(sqlite3.connect(path, isolation_level=None))


def stored_chunks(repo_path) -> dict[str, Chunk]:
    """Every stored chunk by its ID, read from the file itself."""
    with _connect(repo_path) as db:
        rows = db.execute(
            "SELECT id, path, first_line, last_line, git_object_id FROM chunks"
        )
        return {row[0]: Chunk(*row) for row in rows}


def stored_ids(repo_path) -> set[str]:
    return set(stored_chunks(repo_path))


def delete_stored(repo_path, chunk_id) -> None:
    with _connect(repo_path) as db:
        db.execute("DELETE FROM chunks WHERE id = ?", (chunk_id,))
