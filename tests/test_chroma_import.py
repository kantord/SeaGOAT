"""Importing the index that SeaGOAT 1.x made with ChromaDB.

``chroma_index.zip`` was made with chromadb 1.5.9 (what SeaGOAT 1.6.1 used),
saving to its hnswlib files after every 8 writes. It stores the unit vectors
that ``_vectors`` makes again: chunks 0 to 9 with their own vector, then it
deletes 2, gives 3 vector 11, adds 10 and deletes 9. So some chunks are only in
the files, some only in the queue, and the files still hold deleted and old ones.
"""

import logging
import pickle
import sqlite3
import zipfile
from contextlib import closing
from pathlib import Path

import numpy as np
import pytest

from seagoat.cache import Cache
from seagoat.chroma_import import import_rows
from seagoat.embeddings import MiniLMEmbeddingFunction
from seagoat.repository import Repository
from seagoat.sources import vectors
from seagoat.vector_store import Chunk
from tests.fixtures.vector_index import stored_ids

MODEL = MiniLMEmbeddingFunction.MODEL_NAME


def _vectors():
    made = np.random.default_rng(0).normal(size=(12, 384)).astype("float32")
    return made / np.linalg.norm(made, axis=1, keepdims=True)


@pytest.fixture
def old_index(tmp_path):
    folder = tmp_path / "old"
    with zipfile.ZipFile(Path(__file__).parent / "fixtures/chroma_index.zip") as file:
        file.extractall(folder)
    return folder


def _change_database(folder, statement, *parameters):
    with closing(sqlite3.connect(folder / "chroma.sqlite3")) as db, db:
        db.execute(statement, parameters)


def test_imports_current_chunks_with_their_latest_vectors(old_index):
    before = {path: path.read_bytes() for path in old_index.rglob("*.*")}
    made = _vectors()
    expected = {f"id{number}": (number, "old") for number in (0, 1, 4, 5, 6, 7, 8, 10)}
    expected["id3"] = (11, "new")

    rows = {
        chunk.id: (chunk, vector) for chunk, vector in import_rows(old_index, MODEL)
    }

    assert rows.keys() == expected.keys()
    for chunk_id, (vector_number, git_object_id) in expected.items():
        number = int(chunk_id.removeprefix("id"))
        chunk, vector = rows[chunk_id]
        assert chunk == Chunk(chunk_id, f"file{number}.py", number, git_object_id)
        np.testing.assert_allclose(vector, made[vector_number], atol=1e-6)
    assert {path: path.read_bytes() for path in old_index.rglob("*.*")} == before


@pytest.mark.real_embeddings
def test_first_start_after_an_upgrade_uses_the_old_index(repo, old_index):
    cache_folder = Cache("vectors", Path(repo.working_dir), {}).get_cache_folder()
    old_index.rename(cache_folder / "moved")
    for path in (cache_folder / "moved").iterdir():
        path.rename(cache_folder / path.name)

    source = vectors.initialize(Repository(repo.working_dir))

    assert len(source["all_ids"]()) == 9
    assert stored_ids(repo.working_dir) == source["all_ids"]()


def test_nothing_is_imported_without_an_old_index_or_for_another_model(
    old_index, tmp_path
):
    assert list(import_rows(tmp_path, MODEL)) == []
    assert list(import_rows(old_index, "ollama:some-model")) == []
    _change_database(
        old_index,
        "UPDATE collections SET schema_str = replace("
        'schema_str, \'"name":"default"\', \'"name":"ollama"\')',
    )
    assert list(import_rows(old_index, MODEL)) == []


def test_damaged_files_only_cost_the_import(old_index, caplog):
    (data_file,) = old_index.glob("*/data_level0.bin")
    data_file.write_bytes(b"short")

    with caplog.at_level(logging.WARNING):
        assert list(import_rows(old_index, MODEL)) == []
    assert "will be embedded again" in caplog.text


def test_misread_vectors_are_skipped(old_index):
    (data_file,) = old_index.glob("*/data_level0.bin")
    data_file.write_bytes(b"\x01" * data_file.stat().st_size)

    # Only the chunks whose vectors are in the queue
    assert {chunk.id for chunk, _ in import_rows(old_index, MODEL)} == {
        "id3",
        "id7",
        "id8",
        "id10",
    }


def test_pickled_code_is_not_run(old_index, tmp_path):
    class Attack:
        def __reduce__(self):
            return Path.touch, (tmp_path / "attacked",)

    (metadata_file,) = old_index.glob("*/index_metadata.pickle")
    metadata_file.write_bytes(pickle.dumps(Attack()))

    assert list(import_rows(old_index, MODEL)) == []
    assert not (tmp_path / "attacked").exists()
