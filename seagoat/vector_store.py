"""A project's vector index: rows in SQLite, compared with numpy.

A search compares the query with every vector, so results are exact and never
depend on the order in which chunks were added. The vectors stay in memory
between searches, and the first search after a write loads them again.
"""

import sqlite3
import threading
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import NamedTuple

import numpy as np

_SCHEMA = """
CREATE TABLE IF NOT EXISTS chunks (
    row INTEGER PRIMARY KEY,
    id TEXT NOT NULL UNIQUE,
    path TEXT NOT NULL,
    first_line INTEGER NOT NULL,
    last_line INTEGER NOT NULL,
    git_object_id TEXT NOT NULL,
    vector BLOB NOT NULL
)
"""

# Older SQLite versions allow at most 999 parameters in one statement
_MAX_PARAMETERS = 900
# Wait this long for another process that is writing to the same index
_BUSY_TIMEOUT_SECONDS = 30
_VECTOR_TYPE = np.dtype("<f4")


class Chunk(NamedTuple):
    id: str
    path: str
    first_line: int
    last_line: int
    git_object_id: str


class Match(NamedTuple):
    path: str
    first_line: int
    last_line: int
    git_object_id: str
    distance: float


class _Loaded(NamedTuple):
    """Every stored vector, and the database row each one came from."""

    data_version: int
    rows: np.ndarray
    vectors: np.ndarray


def _pages(items: list, size: int = _MAX_PARAMETERS) -> Iterator[list]:
    for start in range(0, len(items), size):
        yield items[start : start + size]


def _placeholders(items: list) -> str:
    return ",".join("?" * len(items))


def _closest_positions(
    vectors: np.ndarray, query: np.ndarray, limit: int
) -> np.ndarray:
    """Positions of the closest vectors, plus any that may tie with them.

    Ranks by matrix multiplication, which is fast but rounds equal vectors
    differently depending on their position. The margin covers that.
    """
    if limit >= len(vectors):
        return np.arange(len(vectors))
    squared_norms = np.einsum("ij,ij->i", vectors, vectors)
    approximate = squared_norms - 2 * (vectors @ query)
    margin = 1e-5 * float(squared_norms.max() + query @ query)
    last = np.partition(approximate, limit - 1)[limit - 1]
    return np.flatnonzero(approximate <= last + margin)


def _exact_distances(vectors: np.ndarray, query: np.ndarray) -> np.ndarray:
    difference = vectors.astype(np.float64) - query
    # Later digits are noise, and differ between CPUs
    return np.round(np.square(difference).sum(axis=1), 6)


class VectorStore:
    """Thread-safe: every method takes the store's lock."""

    def __init__(self, path: Path) -> None:
        self._lock = threading.RLock()
        self._loaded: _Loaded | None = None
        self._db = sqlite3.connect(
            path,
            timeout=_BUSY_TIMEOUT_SECONDS,
            check_same_thread=False,
            isolation_level=None,
        )
        try:
            # Only applies to a new file. A default 4 KB page fits just two rows.
            self._db.execute("PRAGMA page_size = 16384")
            self._db.execute(_SCHEMA)
        except BaseException:
            self._db.close()
            raise

    def close(self) -> None:
        with self._lock:
            self._loaded = None
            self._db.close()

    @contextmanager
    def _transaction(self, write: bool = True):
        with self._lock:
            self._db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            try:
                yield
                self._db.execute("COMMIT")
            except BaseException:
                if self._db.in_transaction:
                    self._db.execute("ROLLBACK")
                raise

    def upsert(self, chunks: Iterable[Chunk], vectors: np.ndarray) -> None:
        """Store one vector per chunk, replacing chunks with the same ID."""
        rows = list(zip(chunks, vectors, strict=True))
        if not rows:
            return
        with self._transaction():
            self._check_dimension(len(rows[0][1]))
            self._db.executemany(
                "INSERT OR REPLACE INTO chunks "
                "(id, path, first_line, last_line, git_object_id, vector) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    (*chunk, np.asarray(vector, _VECTOR_TYPE).tobytes())
                    for chunk, vector in rows
                ),
            )
            self._loaded = None

    def delete(self, ids: Iterable[str]) -> None:
        """Delete chunks; IDs that are not stored are ignored."""
        ids = list(ids)
        if not ids:
            return
        with self._transaction():
            self._db.executemany(
                "DELETE FROM chunks WHERE id = ?", ((chunk_id,) for chunk_id in ids)
            )
            self._loaded = None

    def existing_ids(self, ids: Iterable[str]) -> set[str]:
        """Which of the given IDs are stored."""
        with self._transaction(write=False):
            return {
                chunk_id
                for page in _pages(list(ids))
                for (chunk_id,) in self._db.execute(
                    f"SELECT id FROM chunks WHERE id IN ({_placeholders(page)})",  # noqa: S608
                    page,
                )
            }

    def all_ids(self) -> set[str]:
        with self._transaction(write=False):
            return {
                chunk_id for (chunk_id,) in self._db.execute("SELECT id FROM chunks")
            }

    def search(self, vector: np.ndarray, limit: int) -> list[Match]:
        """The ``limit`` closest chunks by squared Euclidean distance, closest first."""
        if limit < 1:
            return []
        query = np.asarray(vector, dtype=np.float32)
        found = []
        # One read transaction, so the vectors and the rows belong together
        with self._transaction(write=False):
            _, rows, vectors = self._load()
            if not len(rows):
                return []
            self._check_dimension(len(query))
            positions = _closest_positions(vectors, query, limit)
            distances = dict(
                zip(
                    rows[positions].tolist(),
                    _exact_distances(vectors[positions], query).tolist(),
                )
            )
            for page in _pages(list(distances)):
                query_rows = (
                    "SELECT row, id, path, first_line, last_line, git_object_id "  # noqa: S608
                    f"FROM chunks WHERE row IN ({_placeholders(page)})"
                )
                for row, *details in self._db.execute(query_rows, page):
                    found.append((distances[row], *details))
        # Equally distant chunks are ordered by their ID
        return [
            Match(path, first_line, last_line, git_object_id, distance)
            for distance, _, path, first_line, last_line, git_object_id in sorted(
                found
            )[:limit]
        ]

    def _check_dimension(self, dimension: int) -> None:
        stored = self._db.execute(
            "SELECT length(vector) FROM chunks LIMIT 1"
        ).fetchone()
        if stored is not None and stored[0] != dimension * _VECTOR_TYPE.itemsize:
            raise ValueError(
                f"The embedding function returned vectors with {dimension} dimensions, "
                f"but the index has {stored[0] // _VECTOR_TYPE.itemsize}"
            )

    def _load(self) -> _Loaded:
        """The vectors in memory, up to date. Call inside a transaction."""
        # Changes whenever another connection (also another process) commits
        version = self._db.execute("PRAGMA data_version").fetchone()[0]
        if self._loaded is None or self._loaded.data_version != version:
            # Before reading, so the old and new copy are never both in memory
            self._loaded = None
            count, size = self._db.execute(
                "SELECT count(*), coalesce(max(length(vector)), 0) FROM chunks"
            ).fetchone()
            rows = np.empty(count, dtype=np.int64)
            vectors = np.empty((count, size // _VECTOR_TYPE.itemsize), np.float32)
            stored = self._db.execute("SELECT row, vector FROM chunks")
            for position, (row, blob) in enumerate(stored):
                rows[position] = row
                vectors[position] = np.frombuffer(blob, dtype=_VECTOR_TYPE)
            self._loaded = _Loaded(version, rows, vectors)
        return self._loaded
