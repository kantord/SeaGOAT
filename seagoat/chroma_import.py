"""Reads the vectors of an index made by SeaGOAT 1.x, which used ChromaDB.

Embedding a big repository again can take hours, and chunk IDs did not change,
so an upgrade copies the old vectors instead. This reads ChromaDB's files
directly and never changes them. Anything unexpected only costs the import:
the chunks that were not imported are embedded again.

ChromaDB 1.x keeps the newest vectors in an SQLite queue, and the others in the
files of an hnswlib index. The ``embeddings`` table says which rows exist.
"""

import json
import logging
import pickle
import sqlite3
import struct
from collections.abc import Iterator
from contextlib import closing
from pathlib import Path

import numpy as np

from seagoat.embeddings import MiniLMEmbeddingFunction
from seagoat.vector_store import Chunk

logger = logging.getLogger(__name__)

# What ChromaDB called the embedding functions that run this model
_MINILM_FUNCTION_NAMES = {"default", "onnx_mini_lm_l6_v2"}

# hnswlib's header.bin: format version, then offsetLevel0, max_elements,
# cur_element_count, size_data_per_element, label_offset and offsetData
_HNSW_HEADER = struct.Struct("<i6Q")


class _PlainDataUnpickler(pickle.Unpickler):
    """Loads dicts, strings and numbers only: a pickle cannot run code here."""

    def find_class(self, module, name):
        raise pickle.UnpicklingError(f"Unexpected object: {module}.{name}")


def _embedding_function_names(value) -> Iterator[str]:
    """The names of all embedding functions in a collection's configuration."""
    if isinstance(value, dict):
        function = value.get("embedding_function")
        if isinstance(function, dict) and "name" in function:
            yield function["name"]
        for item in value.values():
            yield from _embedding_function_names(item)


def _read_hnsw_vectors(folder: Path) -> tuple[dict[str, int], np.ndarray]:
    """Chunk ID -> position, and the vector at each position."""
    nothing = {}, np.empty((0, MiniLMEmbeddingFunction.DIMENSION), dtype=np.float32)
    if not (folder / "index_metadata.pickle").exists():
        # Small indexes stay in the queue and have no files yet
        return nothing
    with (folder / "index_metadata.pickle").open("rb") as file:
        label_of_id = _PlainDataUnpickler(file).load()["id_to_label"]
    with (folder / "header.bin").open("rb") as file:
        _, _, _, count, size, label_offset, vector_offset = _HNSW_HEADER.unpack(
            file.read(_HNSW_HEADER.size)
        )
    if not count:
        return nothing
    elements = np.memmap(
        folder / "data_level0.bin",
        dtype=np.dtype(
            {
                "names": ["vector", "label"],
                "formats": [("<f4", MiniLMEmbeddingFunction.DIMENSION), "<u8"],
                "offsets": [vector_offset, label_offset],
                "itemsize": size,
            }
        ),
        mode="r",
        shape=(count,),
    )
    position_of_label = {
        label: position for position, label in enumerate(elements["label"].tolist())
    }
    return (
        {
            chunk_id: position_of_label[label]
            for chunk_id, label in label_of_id.items()
            if label in position_of_label
        },
        elements["vector"],
    )


def _read_rows(folder: Path) -> Iterator[tuple[Chunk, np.ndarray]]:
    uri = f"{(folder / 'chroma.sqlite3').as_uri()}?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        collection, *configuration = db.execute(
            "SELECT id, config_json_str, schema_str FROM collections "
            "WHERE name = 'code_data'"
        ).fetchone()
        names = {
            name
            for text in configuration
            for name in _embedding_function_names(json.loads(text or "{}"))
        }
        if not names or not names <= _MINILM_FUNCTION_NAMES:
            return
        segments = dict(
            db.execute(
                "SELECT scope, id FROM segments WHERE collection = ?", (collection,)
            )
        )
        positions, vectors = _read_hnsw_vectors(folder / segments["VECTOR"])
        rows = db.execute(
            """
            SELECT
                embeddings.embedding_id, path.string_value, line.int_value,
                object.string_value,
                (SELECT queue.vector FROM embeddings_queue AS queue
                 WHERE queue.seq_id = newest.seq_id)
            FROM embeddings
            JOIN embedding_metadata AS path
                ON path.id = embeddings.id AND path.key = 'path'
            JOIN embedding_metadata AS line
                ON line.id = embeddings.id AND line.key = 'line'
            JOIN embedding_metadata AS object
                ON object.id = embeddings.id AND object.key = 'git_object_id'
            LEFT JOIN (
                SELECT id, max(seq_id) AS seq_id FROM embeddings_queue
                WHERE topic LIKE '%/' || ? GROUP BY id
            ) AS newest ON newest.id = embeddings.embedding_id
            WHERE embeddings.segment_id = ?
            """,
            (collection, segments["METADATA"]),
        )
        for chunk_id, path, line, git_object_id, queued in rows:
            if queued is not None:
                vector = np.frombuffer(queued, dtype="<f4")
            elif chunk_id in positions:
                vector = vectors[positions[chunk_id]]
            else:
                continue
            # This model only makes unit vectors, so anything else was misread
            if len(vector) == MiniLMEmbeddingFunction.DIMENSION and np.isclose(
                np.linalg.norm(vector), 1, atol=1e-3
            ):
                yield Chunk(chunk_id, path, line, git_object_id), vector


def import_rows(folder: Path, identity: str) -> Iterator[tuple[Chunk, np.ndarray]]:
    """The chunks and vectors of the ChromaDB index in a project's cache folder.

    Only the built-in model is supported: ChromaDB did not record enough about
    other embedding functions to know that their vectors still fit.
    """
    if identity != MiniLMEmbeddingFunction.MODEL_NAME:
        return
    if not (folder / "chroma.sqlite3").exists():
        return
    count = 0
    try:
        for row in _read_rows(folder):
            yield row
            count += 1
    except Exception:
        logger.warning(
            "Could not read all of the old index in %s; "
            "code that was not imported will be embedded again.",
            folder,
            exc_info=True,
        )
    if count:
        logger.info("Imported %s vectors from the old index in %s.", count, folder)
