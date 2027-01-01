"""The semantic search source: finds chunks whose meaning is close to the query."""

import hashlib
import math
from pathlib import Path
from types import SimpleNamespace

from seagoat.cache import Cache
from seagoat.embeddings import (
    INDEX_ROLE,
    QUERY_ROLE,
    get_embedder,
)
from seagoat.repository import Repository
from seagoat.result import Result
from seagoat.utils.config import get_config_values
from seagoat.vector_store import Chunk, Match, VectorStore

# Increase this when what is stored changes. Every format and model has its own
# file, so no code has to convert an index or empty one made by another model.
_INDEX_FORMAT = 2


def index_file_name(identity: str) -> str:
    digest = hashlib.sha256(f"{_INDEX_FORMAT}:{identity}".encode()).hexdigest()
    return f"vectors-{digest[:16]}.sqlite3"


# The probe embedded by probe_embedding(); its value is discarded, only the
# fact that embedding works matters.
_PROBE_TEXT = "probe"


def chunk_metadata(chunk) -> dict:
    """What is stored for one chunk, next to its ID and vector."""
    return {
        "path": chunk.path,
        "first_line": chunk.first_line,
        "last_line": chunk.last_line,
        "git_object_id": chunk.object_id,
    }


def format_results(
    query_text: str, snapshot, matches: list[Match], config, max_lines: float = math.inf
):
    """Turn matches (closest first) into results, using only the given
    repository snapshot: a match is current only if its file is, in the
    snapshot's HEAD, exactly the object it was indexed from.

    Chunks are added while there are fewer than ``max_lines`` result lines; the
    last one is added in full."""
    line_count = 0
    files = {}
    max_vector_distance = config["server"]["vectorSearch"]["maxVectorDistance"]

    for match in matches:
        if match.distance > max_vector_distance or line_count >= max_lines:
            break

        # Files that are not part of the snapshot (deleted from the working
        # tree, ignored, unsupported) and stale vectors are skipped
        if not snapshot.has_file(match.path):
            continue

        if not snapshot.is_up_to_date_git_object(match.path, match.git_object_id):
            continue

        if match.path not in files:
            files[match.path] = Result(query_text, snapshot.get_file(match.path))
        for line in range(match.first_line, match.last_line + 1):
            files[match.path].add_vector_line(line, match.distance)
            line_count += 1

    return list(files.values())


def initialize(repository: Repository):
    config = get_config_values(Path(repository.path))
    cache_folder = Cache("vectors", Path(repository.path), {}).get_cache_folder()

    index_embedder = get_embedder(config, INDEX_ROLE)
    query_embedder = get_embedder(config, QUERY_ROLE)
    store = VectorStore(cache_folder / index_file_name(index_embedder.identity))

    def write_batch(ids, documents, metadatas):
        """Embed and store a self-contained batch.

        Takes plain values only (no chunk objects, no repository), so the
        global indexing scheduler can run it from its own thread.
        """
        chunks = [
            Chunk(id=chunk_id, **metadata)
            for chunk_id, metadata in zip(ids, metadatas, strict=True)
        ]
        if not chunks:
            return
        vectors = index_embedder.embed(documents)
        # Storage errors are not wrapped in EmbeddingError: the indexing
        # worker must be able to tell embedding problems from storage
        # problems to pick the right recovery strategy.
        store.upsert(chunks, vectors)

    def cache_batch(chunks):
        chunks = list(chunks)
        write_batch(
            [chunk.chunk_id for chunk in chunks],
            [chunk.chunk for chunk in chunks],
            [chunk_metadata(chunk) for chunk in chunks],
        )

    def fetch_in_snapshot(query_text: str, limit: int, query_snapshot):
        # Slightly overfetch results as it will sorted using a different score later
        search_config = config["server"]["vectorSearch"]
        max_lines = int((limit + 1) * search_config["nResultsMultiplier"])
        # Every chunk has at least one line, so more chunks are never needed
        max_chunks = min(max_lines, search_config["maxChunksToFetch"])
        (query_vector,) = query_embedder.embed([query_text])
        matches = store.search(query_vector, max_chunks)
        return format_results(
            query_text, query_snapshot.repository, matches, config, max_lines
        )

    def fetch(query_text: str, limit: int):
        # Standalone use: read the repository's currently published snapshot
        return fetch_in_snapshot(
            query_text, limit, SimpleNamespace(repository=repository.snapshot)
        )

    def probe_embedding():
        index_embedder.embed([_PROBE_TEXT])

    return {
        "fetch": fetch,
        "fetch_in_snapshot": fetch_in_snapshot,
        "cache_batch": cache_batch,
        "write_batch": write_batch,
        "probe_embedding": probe_embedding,
        "indexed_ids": store.existing_ids,
        "all_ids": store.all_ids,
        "delete_ids": store.delete,
        "close": store.close,
    }
