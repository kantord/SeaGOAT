"""The batch contract the indexing worker relies on: cache_batch, write_batch,
probe_embedding, indexed_ids and the EmbeddingError type. Uses a real index
with deterministic fake embeddings; no models are downloaded.
"""

import sqlite3
import threading
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from seagoat.embeddings import INDEX_ROLE, QUERY_ROLE, Embedder, EmbeddingError
from seagoat.repository import Repository
from seagoat.sources import vectors
from seagoat.vector_store import Chunk, VectorStore
from tests.fixtures.vector_index import (
    DeterministicEmbeddingFunction,
    SwitchableEmbeddingFunction,
    make_chunk,
    stored_chunks,
    stored_ids,
)


def _initialize(tmp_path, index_function, query_function=None):
    functions = {
        INDEX_ROLE: index_function,
        QUERY_ROLE: query_function or index_function,
    }
    with patch.object(
        vectors,
        "get_embedder",
        side_effect=lambda config, role: Embedder(functions[role]),
    ):
        return vectors.initialize(Repository(str(tmp_path)))


def test_cache_batch_stores_partial_batch_immediately_with_metadata(tmp_path):
    source = _initialize(tmp_path, DeterministicEmbeddingFunction())

    source["cache_batch"](
        [
            make_chunk("id-1", "apple pie"),
            make_chunk("id-2", "banana bread", lines=(42, 50), path="dir/notes.txt"),
            make_chunk("id-3", "cherry cake", lines=(7, 7), object_id="obj-3"),
        ]
    )

    assert stored_chunks(tmp_path) == {
        "id-1": Chunk("id-1", "recipes.txt", 3, 3, "deadbeef"),
        "id-2": Chunk("id-2", "dir/notes.txt", 42, 50, "deadbeef"),
        "id-3": Chunk("id-3", "recipes.txt", 7, 7, "obj-3"),
    }


def test_cache_batch_empty_is_noop(tmp_path):
    embedding_function = DeterministicEmbeddingFunction()
    source = _initialize(tmp_path, embedding_function)

    source["cache_batch"]([])

    assert embedding_function.calls == []
    assert stored_ids(tmp_path) == set()


def test_embedding_failure_is_typed_and_stores_nothing(tmp_path):
    embedding_function = SwitchableEmbeddingFunction()
    source = _initialize(tmp_path, embedding_function)

    embedding_function.fail = True
    with pytest.raises(EmbeddingError, match="model exploded"):
        source["cache_batch"]([make_chunk("doomed", "never stored")])

    embedding_function.fail = False
    source["cache_batch"]([make_chunk("kept", "stored later")])
    assert stored_ids(tmp_path) == {"kept"}


def test_storage_failure_is_not_an_embedding_error(tmp_path):
    source = _initialize(tmp_path, DeterministicEmbeddingFunction())

    with (
        patch.object(
            VectorStore, "upsert", side_effect=sqlite3.OperationalError("disk full")
        ),
        pytest.raises(sqlite3.OperationalError, match="disk full"),
    ):
        source["cache_batch"]([make_chunk("id-1", "hello")])


def test_probe_embedding_embeds_one_short_text_without_storing(tmp_path):
    embedding_function = SwitchableEmbeddingFunction()
    source = _initialize(tmp_path, embedding_function)

    source["probe_embedding"]()

    assert embedding_function.calls == [["probe"]]
    embedding_function.fail = True
    with pytest.raises(EmbeddingError, match="model exploded"):
        source["probe_embedding"]()
    assert stored_ids(tmp_path) == set()


def test_indexed_ids_finds_existing_ids_and_skips_missing(tmp_path):
    source = _initialize(tmp_path, DeterministicEmbeddingFunction())
    source["cache_batch"]([make_chunk(chunk_id, chunk_id) for chunk_id in "abc"])

    assert source["indexed_ids"](["a", "missing", "c"]) == {"a", "c"}
    assert source["indexed_ids"]([]) == set()


class _BlockingEmbeddingFunction(DeterministicEmbeddingFunction):
    """Deterministic embedding function that blocks until released."""

    def __init__(self):
        super().__init__()
        self.started = threading.Event()
        self.release = threading.Event()

    def __call__(self, input):  # pylint: disable=redefined-builtin
        self.started.set()
        if not self.release.wait(30):
            raise TimeoutError("indexing embedding was never released")
        return super().__call__(input)


def test_query_completes_while_indexing_embed_is_blocked(tmp_path):
    index_function = _BlockingEmbeddingFunction()
    query_function = DeterministicEmbeddingFunction()
    source = _initialize(tmp_path, index_function, query_function)
    batch_thread = threading.Thread(
        target=source["cache_batch"],
        args=([make_chunk("id-1", "blocked chunk")],),
        daemon=True,
    )
    batch_thread.start()
    assert index_function.started.wait(5), "indexing batch never started embedding"

    try:
        assert (
            source["fetch_in_snapshot"](
                "query text", 10, SimpleNamespace(repository=MagicMock())
            )
            == []
        )
        assert query_function.calls == [["query text"]]
        assert batch_thread.is_alive()
    finally:
        index_function.release.set()
        batch_thread.join(5)
    assert not batch_thread.is_alive()
