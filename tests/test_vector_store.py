import numpy as np
import pytest

from seagoat import vector_store
from seagoat.vector_store import Chunk, IndexReplaced, VectorStore


def _chunks(*ids):
    return [Chunk(chunk_id, f"{chunk_id}.py", 1, "object") for chunk_id in ids]


def _paths(store, query, limit=10):
    return [match.path.removesuffix(".py") for match in store.search(query, limit)]


@pytest.fixture
def open_store(tmp_path):
    stores = []

    def _open(identity="model", **kwargs):
        stores.append(VectorStore(tmp_path / "index.sqlite3", identity, **kwargs))
        return stores[-1]

    yield _open
    for store in stores:
        store.close()


def _random_vectors(count, seed=0):
    return np.random.default_rng(seed).normal(size=(count, 8)).astype(np.float32)


@pytest.mark.parametrize("space", ["l2", "cosine"])
def test_search_returns_the_exact_closest_chunks(open_store, space):
    vectors = _random_vectors(500)
    query = _random_vectors(1, seed=1)[0]
    store = open_store(space=space)
    store.upsert(_chunks(*map(str, range(500))), vectors)

    if space == "l2":
        expected = ((vectors - query) ** 2).sum(axis=1)
    else:
        expected = 1 - vectors @ query / (
            np.linalg.norm(vectors, axis=1) * np.linalg.norm(query)
        )
    closest = np.argsort(expected)[:20]
    matches = store.search(query, 20)

    assert [match.path for match in matches] == [f"{index}.py" for index in closest]
    assert [match.distance for match in matches] == pytest.approx(
        expected[closest].tolist(), abs=1e-5
    )


def test_search_handles_empty_index_and_small_limits(open_store):
    store = open_store()
    assert store.search(np.ones(2), 5) == []
    store.upsert(_chunks("a"), np.ones((1, 2)))
    assert store.search(np.ones(2), 0) == []
    assert _paths(store, np.ones(2), 5) == ["a"]


def test_equal_distances_do_not_depend_on_insertion_order(tmp_path):
    ids = [f"{index:03}" for index in range(100)]
    vector = _random_vectors(1)[0]
    for name, order in (("one", ids), ("two", ids[::-1])):
        store = VectorStore(tmp_path / name, "model")
        store.upsert(_chunks(*order), np.stack([vector] * 100))
        assert _paths(store, vector, 7) == ids[:7]
        store.close()


def test_memory_stays_equal_to_the_stored_index(open_store):
    """Random writes between searches give the same results as a fresh load."""
    generator = np.random.default_rng(7)
    store = open_store()
    query = _random_vectors(1, seed=2)[0]
    for step in range(30):
        ids = [str(number) for number in generator.integers(0, 200, size=15)]
        if step % 3 == 2:
            store.delete(ids)
        else:
            store.upsert(_chunks(*ids), _random_vectors(15, seed=step))
        in_memory = store.search(query, 25)
        assert store._loaded
        assert in_memory == open_store().search(query, 25)


def test_index_can_be_emptied_and_filled_again(open_store):
    store = open_store()
    store.upsert(_chunks("a", "b"), _random_vectors(2))
    assert len(store.search(np.ones(8), 5)) == 2
    store.delete(["a", "b", "missing"])
    assert store.search(np.ones(8), 5) == []
    store.upsert(_chunks("c"), _random_vectors(1))
    assert _paths(store, np.ones(8)) == ["c"]


def test_search_sees_writes_of_other_connections(open_store):
    reader, writer = open_store(), open_store()
    writer.upsert(_chunks("a"), np.ones((1, 2)))
    assert _paths(reader, np.ones(2)) == ["a"]
    writer.upsert(_chunks("b"), np.ones((1, 2)))
    assert _paths(reader, np.ones(2)) == ["a", "b"]
    writer.delete(["a"])
    assert _paths(reader, np.ones(2)) == ["b"]


def test_repeated_id_in_one_batch_keeps_the_last(open_store):
    store = open_store()
    store.upsert(_chunks("a", "a"), np.array([[0.0, 1.0], [1.0, 0.0]]))
    (match,) = store.search(np.array([1.0, 0.0]), 5)
    assert match.distance == 0


def test_ids_are_looked_up_beyond_one_statement(open_store):
    store = open_store()
    ids = [str(number) for number in range(vector_store._MAX_PARAMETERS * 2 + 1)]
    store.upsert(_chunks(*ids), _random_vectors(len(ids)))
    assert store.existing_ids([*ids, "missing"]) == set(ids)
    assert store.all_ids() == set(ids)
    store.delete(ids[1:])
    assert store.all_ids() == {"0"}


def test_changing_the_model_empties_the_index(open_store):
    old = open_store("old")
    old.upsert(_chunks("a"), np.ones((1, 2)))
    assert open_store("old").all_ids() == {"a"}

    new = open_store("new")
    assert new.all_ids() == set()

    # A server that still runs with the old model must not mix its vectors in
    with pytest.raises(IndexReplaced):
        old.upsert(_chunks("b"), np.ones((1, 2)))
    with pytest.raises(IndexReplaced):
        old.search(np.ones(2), 5)
    new.upsert(_chunks("c"), np.ones((1, 3)))
    assert _paths(new, np.ones(3)) == ["c"]


def test_rejects_vectors_of_another_dimension(open_store):
    store = open_store()
    store.upsert(_chunks("a"), np.ones((1, 2)))
    with pytest.raises(ValueError, match="3 dimensions"):
        store.upsert(_chunks("b"), np.ones((1, 3)))
    assert store.all_ids() == {"a"}
    assert _paths(store, np.ones(2)) == ["a"]


def test_imports_rows_only_when_the_index_is_new(open_store):
    imports = []

    def import_rows():
        imports.append(1)
        return [(_chunks("old")[0], np.ones(2))]

    store = open_store(import_rows=import_rows)
    assert _paths(store, np.ones(2)) == ["old"]
    store.delete(["old"])
    assert open_store(import_rows=import_rows).all_ids() == set()
    assert imports == [1]
