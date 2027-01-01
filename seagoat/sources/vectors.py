"""The semantic search source: finds chunks whose meaning is close to the query."""

from functools import partial
from pathlib import Path
from types import SimpleNamespace

from seagoat.cache import Cache
from seagoat.chroma_import import import_rows
from seagoat.embeddings import (
    INDEX_ROLE,
    QUERY_ROLE,
    embed,
    get_embedding_function,
    get_embedding_lock,
    index_identity,
)
from seagoat.repository import Repository
from seagoat.result import Result
from seagoat.utils.config import get_config_values
from seagoat.vector_store import Chunk, Match, VectorStore

INDEX_FILE_NAME = "vectors.sqlite3"

# The probe embedded by probe_embedding(); its value is discarded, only the
# fact that embedding works matters.
_PROBE_TEXT = "probe"


def chunk_metadata(chunk) -> dict:
    """What is stored for one chunk, next to its ID and vector."""
    return {
        "path": chunk.path,
        "line": chunk.codeline,
        "git_object_id": chunk.object_id,
    }


def format_results(query_text: str, snapshot, matches: list[Match], config):
    """Turn matches (closest first) into results, using only the given
    repository snapshot: a match is current only if its file is, in the
    snapshot's HEAD, exactly the object it was indexed from."""
    files = {}
    max_vector_distance = config["server"]["vectorSearch"]["maxVectorDistance"]

    for match in matches:
        if match.distance > max_vector_distance:
            break

        # Files that are not part of the snapshot (deleted from the working
        # tree, ignored, unsupported) and stale vectors are skipped
        if not snapshot.has_file(match.path):
            continue

        if not snapshot.is_up_to_date_git_object(match.path, match.git_object_id):
            continue

        if match.path not in files:
            files[match.path] = Result(query_text, snapshot.get_file(match.path))
        files[match.path].add_vector_line(match.line, match.distance)

    return list(files.values())


def initialize(repository: Repository):
    config = get_config_values(Path(repository.path))
    cache_folder = Cache("vectors", Path(repository.path), {}).get_cache_folder()

    embed_for_index = partial(
        embed,
        index_function := get_embedding_function(config, INDEX_ROLE),
        get_embedding_lock(config, INDEX_ROLE),
    )
    embed_for_query = partial(
        embed,
        get_embedding_function(config, QUERY_ROLE),
        get_embedding_lock(config, QUERY_ROLE),
    )
    identity = index_identity(config, index_function)
    default_space = getattr(index_function, "default_space", None)
    store = VectorStore(
        cache_folder / INDEX_FILE_NAME,
        identity,
        space=default_space() if default_space is not None else "l2",
        import_rows=partial(import_rows, cache_folder, identity),
    )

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
        vectors = embed_for_index(documents)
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
        n_results = min(
            int((limit + 1) * search_config["nResultsMultiplier"]),
            search_config["maxChunksToFetch"],
        )
        matches = store.search(embed_for_query([query_text])[0], n_results)
        return format_results(query_text, query_snapshot.repository, matches, config)

    def fetch(query_text: str, limit: int):
        # Standalone use: read the repository's currently published snapshot
        return fetch_in_snapshot(
            query_text, limit, SimpleNamespace(repository=repository.snapshot)
        )

    def probe_embedding():
        embed_for_index([_PROBE_TEXT])

    def cache_repo():
        # The index does not need any repo cache action
        pass

    return {
        "fetch": fetch,
        "fetch_in_snapshot": fetch_in_snapshot,
        "cache_batch": cache_batch,
        "write_batch": write_batch,
        "probe_embedding": probe_embedding,
        "indexed_ids": store.existing_ids,
        "all_ids": store.all_ids,
        "delete_ids": store.delete,
        "cache_repo": cache_repo,
        "close": store.close,
    }
