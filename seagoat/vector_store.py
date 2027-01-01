"""A project's vector index: rows in SQLite, compared with numpy.

SQLite is the durable record. The first search also loads every vector into
memory, and later writes keep that copy up to date. A search compares the
query with every vector, so results are exact and never depend on the order in
which chunks were added.
"""

import sqlite3
import threading
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import NamedTuple

import numpy as np

_SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS chunks (
    row INTEGER PRIMARY KEY,
    id TEXT NOT NULL UNIQUE,
    path TEXT NOT NULL,
    line INTEGER NOT NULL,
    git_object_id TEXT NOT NULL,
    vector BLOB NOT NULL
);
"""

# Older SQLite versions allow at most 999 parameters in one statement
_MAX_PARAMETERS = 900
_LOAD_ROWS = 4096
# Wait this long for another process that is writing to the same index
_BUSY_TIMEOUT_SECONDS = 30
_VECTOR_TYPE = np.dtype("<f4")


class Chunk(NamedTuple):
    id: str
    path: str
    line: int
    git_object_id: str


class Match(NamedTuple):
    path: str
    line: int
    git_object_id: str
    distance: float


class IndexReplaced(RuntimeError):
    """Another process rebuilt this index for a different embedding model."""


def _pages(items: list, size: int = _MAX_PARAMETERS) -> Iterator[list]:
    for start in range(0, len(items), size):
        yield items[start : start + size]


def _placeholders(items: list) -> str:
    return ",".join("?" * len(items))


class VectorStore:
    """Thread-safe: every method takes the store's lock.

    ``identity`` names the embedding model. Vectors of different models cannot
    be compared, so opening an index made with another one empties it, and the
    next indexing plan finds every chunk missing.

    ``space`` is ``"l2"`` (squared Euclidean distance) or ``"cosine"`` (one
    minus the cosine similarity).

    ``import_rows`` is called once, when the index is created, and may return
    existing ``(chunk, vector)`` rows to start with.
    """

    def __init__(
        self,
        path: Path,
        identity: str,
        space: str = "l2",
        import_rows: Callable[[], Iterable[tuple[Chunk, np.ndarray]]] | None = None,
    ) -> None:
        if space not in ("l2", "cosine"):
            raise ValueError(f"Unsupported vector space: {space!r}")
        self._identity = identity
        self._space = space
        self._lock = threading.RLock()
        # The in-memory copy, in any order, made by the first search.
        # Only the first _count entries of each array are in use.
        self._loaded = False
        self._vectors = np.empty((0, 0), dtype=np.float32)
        self._rows = np.empty(0, dtype=np.int64)
        self._count = 0
        self._data_version: int | None = None
        self._db = sqlite3.connect(
            path,
            timeout=_BUSY_TIMEOUT_SECONDS,
            check_same_thread=False,
            isolation_level=None,
        )
        try:
            # Only applies to a new file. A default 4 KB page fits just two rows.
            self._db.execute("PRAGMA page_size = 16384")
            self._open(import_rows)
        except BaseException:
            self._db.close()
            raise

    def _open(self, import_rows) -> None:
        with self._transaction(check_identity=False):
            for statement in _SCHEMA.split(";"):
                self._db.execute(statement)
            stored = self._stored_identity()
            if stored == self._identity:
                return
            if stored is not None:
                self._db.execute("DELETE FROM chunks")
            elif import_rows is not None:
                self._db.executemany(
                    "INSERT INTO chunks (id, path, line, git_object_id, vector) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (
                        (*chunk, np.asarray(vector, _VECTOR_TYPE).tobytes())
                        for chunk, vector in import_rows()
                    ),
                )
            self._db.execute(
                "INSERT OR REPLACE INTO meta VALUES ('identity', ?)", (self._identity,)
            )

    def close(self) -> None:
        with self._lock:
            self._unload()
            self._db.close()

    @contextmanager
    def _transaction(self, write: bool = True, check_identity: bool = True):
        with self._lock:
            self._db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            try:
                if check_identity and self._stored_identity() != self._identity:
                    raise IndexReplaced(
                        "The vector index was rebuilt for a different embedding "
                        "function. Restart SeaGOAT to use the current configuration."
                    )
                yield
                self._db.execute("COMMIT")
            except BaseException:
                if self._db.in_transaction:
                    self._db.execute("ROLLBACK")
                raise

    def _stored_identity(self) -> str | None:
        found = self._db.execute(
            "SELECT value FROM meta WHERE key = 'identity'"
        ).fetchone()
        return found[0] if found else None

    def upsert(self, chunks: Iterable[Chunk], vectors: np.ndarray) -> None:
        """Store one vector per chunk, replacing chunks with the same ID."""
        # A repeated ID keeps its last vector
        by_id = {
            chunk.id: (chunk, vector)
            for chunk, vector in zip(chunks, vectors, strict=True)
        }
        if not by_id:
            return
        ids = list(by_id)
        new_vectors = np.stack([vector for _, vector in by_id.values()]).astype(
            _VECTOR_TYPE
        )
        with self._lock:
            with self._transaction():
                self._check_dimension(new_vectors.shape[1])
                replaced = self._rows_of(ids)
                self._db.executemany(
                    "INSERT INTO chunks (id, path, line, git_object_id, vector) "
                    "VALUES (?, ?, ?, ?, ?) ON CONFLICT (id) DO UPDATE SET "
                    "path = excluded.path, line = excluded.line, "
                    "git_object_id = excluded.git_object_id, vector = excluded.vector",
                    (
                        (*chunk, vector.tobytes())
                        for (chunk, _), vector in zip(by_id.values(), new_vectors)
                    ),
                )
                rows = self._rows_of(ids)
            if self._memory_is_current():
                self._forget(list(replaced.values()))
                self._remember([rows[chunk_id] for chunk_id in ids], new_vectors)

    def delete(self, ids: Iterable[str]) -> None:
        """Delete chunks; IDs that are not stored are ignored."""
        ids = list(ids)
        if not ids:
            return
        with self._lock:
            with self._transaction():
                rows = self._rows_of(ids)
                self._db.executemany(
                    "DELETE FROM chunks WHERE row = ?",
                    ((row,) for row in rows.values()),
                )
            if self._memory_is_current():
                self._forget(list(rows.values()))

    def existing_ids(self, ids: Iterable[str]) -> set[str]:
        """Which of the given IDs are stored."""
        with self._transaction(write=False):
            return set(self._rows_of(list(ids)))

    def all_ids(self) -> set[str]:
        with self._transaction(write=False):
            return {
                chunk_id for (chunk_id,) in self._db.execute("SELECT id FROM chunks")
            }

    def search(self, vector: np.ndarray, limit: int) -> list[Match]:
        """The ``limit`` closest chunks, closest first."""
        if limit < 1:
            return []
        query = np.asarray(vector, dtype=np.float32)
        if self._space == "cosine":
            query = self._normalized(query[np.newaxis])[0]
        found = []
        # One read transaction, so the vectors and the rows belong together
        with self._transaction(write=False):
            if not self._memory_is_current():
                self._load()
            if not self._count:
                return []
            self._check_dimension(len(query))
            positions = self._closest_positions(query, limit)
            distances = dict(
                zip(
                    self._rows[positions].tolist(),
                    self._exact_distances(positions, query).tolist(),
                )
            )
            for page in _pages(list(distances)):
                query_rows = (
                    "SELECT row, id, path, line, git_object_id FROM chunks "  # noqa: S608
                    f"WHERE row IN ({_placeholders(page)})"
                )
                for row, *details in self._db.execute(query_rows, page):
                    found.append((distances[row], *details))
        # Equally distant chunks are ordered by their ID
        return [
            Match(path, line, git_object_id, distance)
            for distance, _, path, line, git_object_id in sorted(found)[:limit]
        ]

    def _closest_positions(self, query: np.ndarray, limit: int) -> np.ndarray:
        """Positions of the closest vectors, plus any that may tie with them.

        Ranks by matrix multiplication, which is fast but rounds equal vectors
        differently depending on their position. The margin covers that.
        """
        if limit >= self._count:
            return np.arange(self._count)
        vectors = self._vectors[: self._count]
        similarities = vectors @ query
        if self._space == "l2":
            squared_norms = np.einsum("ij,ij->i", vectors, vectors)
            approximate = squared_norms - 2 * similarities
            margin = 1e-5 * float(squared_norms.max() + query @ query)
        else:
            approximate = -similarities
            margin = 1e-5
        last = np.partition(approximate, limit - 1)[limit - 1]
        return np.flatnonzero(approximate <= last + margin)

    def _exact_distances(self, positions: np.ndarray, query: np.ndarray) -> np.ndarray:
        difference = self._vectors[positions].astype(np.float64) - query
        distances = np.square(difference).sum(axis=1)
        if self._space == "cosine":
            # For unit vectors, this is one minus the cosine similarity
            distances /= 2
        # Later digits are noise, and differ between CPUs
        return np.round(distances, 6)

    def _rows_of(self, ids: list[str]) -> dict[str, int]:
        found: dict[str, int] = {}
        for page in _pages(ids):
            found.update(
                self._db.execute(
                    f"SELECT id, row FROM chunks WHERE id IN ({_placeholders(page)})",  # noqa: S608
                    page,
                )
            )
        return found

    def _check_dimension(self, dimension: int) -> None:
        stored = self._db.execute(
            "SELECT length(vector) FROM chunks LIMIT 1"
        ).fetchone()
        if stored is not None and stored[0] != dimension * _VECTOR_TYPE.itemsize:
            raise ValueError(
                f"The embedding function returned vectors with {dimension} dimensions, "
                f"but the index has {stored[0] // _VECTOR_TYPE.itemsize}"
            )

    def _current_data_version(self) -> int:
        # Changes whenever another connection (also another process) commits
        return self._db.execute("PRAGMA data_version").fetchone()[0]

    def _memory_is_current(self) -> bool:
        if self._loaded and self._data_version != self._current_data_version():
            self._unload()
        return self._loaded

    def _unload(self) -> None:
        self._loaded = False
        self._vectors = np.empty((0, 0), dtype=np.float32)
        self._rows = np.empty(0, dtype=np.int64)
        self._count = 0

    def _load(self) -> None:
        """Read every vector into memory. Call inside a transaction."""
        self._data_version = self._current_data_version()
        count = self._db.execute("SELECT count(*) FROM chunks").fetchone()[0]
        self._rows = np.empty(count, dtype=np.int64)
        self._vectors = np.empty((count, 0), dtype=np.float32)
        self._count = 0
        cursor = self._db.execute("SELECT row, vector FROM chunks")
        while page := cursor.fetchmany(_LOAD_ROWS):
            rows, blobs = zip(*page)
            vectors = np.frombuffer(b"".join(blobs), dtype=_VECTOR_TYPE)
            self._remember(list(rows), vectors.reshape(len(rows), -1))
        self._loaded = True

    @staticmethod
    def _normalized(vectors: np.ndarray) -> np.ndarray:
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms[norms == 0] = 1
        return vectors / norms

    def _remember(self, rows: list[int], vectors: np.ndarray) -> None:
        """Add vectors to the in-memory copy."""
        if self._space == "cosine":
            vectors = self._normalized(vectors)
        if not self._count:
            # The first vectors decide the dimension
            capacity = max(len(rows), len(self._rows))
            self._vectors = np.empty((capacity, vectors.shape[1]), dtype=np.float32)
            self._rows = np.empty(capacity, dtype=np.int64)
        end = self._count + len(rows)
        if end > len(self._rows):
            # Grow by a quarter, so adding many small batches copies rarely
            capacity = max(end, len(self._rows) * 5 // 4)
            grown = np.empty((capacity, vectors.shape[1]), dtype=np.float32)
            grown[: self._count] = self._vectors[: self._count]
            self._vectors = grown
            self._rows = np.resize(self._rows, capacity)
        self._vectors[self._count : end] = vectors
        self._rows[self._count : end] = rows
        self._count = end

    def _forget(self, rows: list[int]) -> None:
        """Drop rows from the in-memory copy, moving the last ones into the gaps."""
        if not rows:
            return
        dropped = np.isin(self._rows[: self._count], rows)
        count = self._count - int(dropped.sum())
        gaps = np.flatnonzero(dropped[:count])
        movable = count + np.flatnonzero(~dropped[count:])
        self._vectors[gaps] = self._vectors[movable]
        self._rows[gaps] = self._rows[movable]
        self._count = count
