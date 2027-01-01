"""Turning text into vectors: the built-in models and the registry of instances.

An embedding function is any callable that takes a list of texts and returns
one vector per text. It may also define:

- ``default_space()``: ``"l2"`` or ``"cosine"``, how its vectors are compared
  (see ``seagoat.vector_store``). Without it, ``"l2"`` is used.
- ``index_identity()``: a string naming the model. Vectors made under the same
  identity can be compared. Without it, a hash of the configuration is used,
  so any change to the configured name or arguments re-embeds the code.
"""

import hashlib
import importlib
import json
import os
import shutil
import tarfile
import tempfile
import threading
from functools import cached_property
from pathlib import Path
from typing import Any

import numpy as np
import requests
from filelock import FileLock
from tqdm import tqdm

# One embedding function instance is built per process and embedding key and
# shared by all projects. Each key gets one instance per role: "index" for
# batch writes and probes, "query" for search text embedding. Indexing and
# queries use different instances, so one lane never waits for the other.
INDEX_ROLE = "index"
QUERY_ROLE = "query"

_EMBEDDING_FUNCTION_LOCK = threading.Lock()
_EMBEDDING_FUNCTIONS = {}  # (embedding_key, role) -> embedding function
_EMBEDDING_LOCKS = {}  # (embedding_key, role) -> lock serializing its calls

# The built-in ONNX model uses every CPU core while embedding. The indexing
# instance is capped to half the cores so queries keep the rest for
# themselves instead of competing with the indexing lane for CPU.
INDEXING_ONNX_INTRA_OP_THREADS = max(1, (os.cpu_count() or 2) // 2)


class EmbeddingError(RuntimeError):
    """Raised when the configured embedding function itself fails.

    Storage errors are deliberately NOT wrapped in this type, so the indexing
    worker can recover from them separately.
    """


class MiniLMEmbeddingFunction:
    """The all-MiniLM-L6-v2 sentence embedding model, run with ONNX Runtime.

    Uses the ONNX export that Chroma publishes, in the folder where SeaGOAT
    versions before 2.0 (through ChromaDB) already downloaded it. Tokenizing
    and pooling must stay the same as in ChromaDB's ONNXMiniLM_L6_V2, because
    vectors made by it are still in use (see ``seagoat.chroma_import``).
    """

    MODEL_NAME = "all-MiniLM-L6-v2"
    DIMENSION = 384
    MAX_TOKENS = 256
    BATCH_SIZE = 32
    DOWNLOAD_URL = (
        "https://chroma-onnx-models.s3.amazonaws.com/all-MiniLM-L6-v2/onnx.tar.gz"
    )
    DOWNLOAD_SHA256 = "913d7300ceae3b2dbc2c50d1de4baacab4be7b9380491c27fab7418616a16ec3"
    # model.onnx is last: it only appears once the other files are complete
    MODEL_FILES = (
        "config.json",
        "special_tokens_map.json",
        "tokenizer_config.json",
        "tokenizer.json",
        "vocab.txt",
        "model.onnx",
    )

    def __init__(
        self,
        preferred_providers: list[str] | None = None,
        intra_op_threads: int | None = None,
        space: str = "l2",
    ) -> None:
        self.preferred_providers = preferred_providers
        self.intra_op_threads = intra_op_threads
        self._space = space

    def default_space(self) -> str:
        return self._space

    def index_identity(self) -> str:
        return self.MODEL_NAME

    @classmethod
    def model_folder(cls) -> Path:
        return (
            Path.home() / ".cache" / "chroma" / "onnx_models" / cls.MODEL_NAME / "onnx"
        )

    @classmethod
    def _has_model_files(cls) -> bool:
        folder = cls.model_folder()
        return all((folder / name).is_file() for name in cls.MODEL_FILES)

    @classmethod
    def ensure_downloaded(cls) -> None:
        """Download and unpack the model unless it is already there.

        Files are moved into place only when complete, and threads and
        processes take turns, so nobody ever loads a partly written model.
        """
        if cls._has_model_files():
            return
        folder = cls.model_folder()
        folder.mkdir(parents=True, exist_ok=True)
        with FileLock(folder.parent / "seagoat-download.lock"):
            if cls._has_model_files():
                return
            with tempfile.TemporaryDirectory(dir=folder.parent) as temporary:
                archive = Path(temporary) / "onnx.tar.gz"
                cls._download(archive)
                with tarfile.open(archive, "r:gz") as tar:
                    for name in cls.MODEL_FILES:
                        source = tar.extractfile(f"onnx/{name}")
                        if source is None:
                            raise RuntimeError(f"{name} is not a file in {archive}")
                        unpacked = Path(temporary) / name
                        with source, unpacked.open("wb") as target:
                            shutil.copyfileobj(source, target)
                        unpacked.replace(folder / name)

    @classmethod
    def _download(cls, target: Path) -> None:
        digest = hashlib.sha256()
        with requests.get(cls.DOWNLOAD_URL, stream=True, timeout=60) as response:
            response.raise_for_status()
            total = int(response.headers.get("content-length", 0))
            with (
                target.open("wb") as file,
                tqdm(
                    desc="Downloading the embedding model",
                    total=total,
                    unit="iB",
                    unit_scale=True,
                    unit_divisor=1024,
                ) as progress,
            ):
                for block in response.iter_content(chunk_size=1 << 20):
                    file.write(block)
                    digest.update(block)
                    progress.update(len(block))
        if digest.hexdigest() != cls.DOWNLOAD_SHA256:
            raise RuntimeError(
                f"{cls.DOWNLOAD_URL} does not have the expected SHA-256 hash: "
                "the download is corrupted, or the file was changed"
            )

    @cached_property
    def _tokenizer(self) -> Any:
        from tokenizers import Tokenizer

        tokenizer = Tokenizer.from_file(str(self.model_folder() / "tokenizer.json"))
        tokenizer.enable_truncation(max_length=self.MAX_TOKENS)
        tokenizer.enable_padding(pad_id=0, pad_token="[PAD]", length=self.MAX_TOKENS)  # noqa: S106
        return tokenizer

    @cached_property
    def _session(self) -> Any:
        import onnxruntime

        available = onnxruntime.get_available_providers()
        providers = self.preferred_providers or available
        if not set(providers) <= set(available):
            raise ValueError(
                f"preferred_providers must be among the available ones: {available}"
            )
        options = onnxruntime.SessionOptions()
        options.log_severity_level = 3
        if self.intra_op_threads is not None:
            options.intra_op_num_threads = self.intra_op_threads
        return onnxruntime.InferenceSession(
            str(self.model_folder() / "model.onnx"),
            # CoreML is slower than the CPU for this model
            providers=[p for p in providers if p != "CoreMLExecutionProvider"],
            sess_options=options,
        )

    def __call__(self, input: list[str]) -> np.ndarray:  # pylint: disable=redefined-builtin
        self.ensure_downloaded()
        texts = list(input)
        batches = [
            self._embed_batch(texts[start : start + self.BATCH_SIZE])
            for start in range(0, len(texts), self.BATCH_SIZE)
        ]
        if not batches:
            return np.empty((0, self.DIMENSION), dtype=np.float32)
        return np.concatenate(batches)

    def _embed_batch(self, texts: list[str]) -> np.ndarray:
        encoded = [self._tokenizer.encode(text) for text in texts]
        input_ids = np.array([item.ids for item in encoded], dtype=np.int64)
        attention_mask = np.array(
            [item.attention_mask for item in encoded], dtype=np.int64
        )
        token_vectors = self._session.run(
            None,
            {
                "input_ids": input_ids,
                "attention_mask": attention_mask,
                "token_type_ids": np.zeros_like(input_ids),
            },
        )[0]
        # Mean of the vectors of the real (not padding) tokens, as a unit vector
        mask = attention_mask[:, :, np.newaxis]
        vectors = (token_vectors * mask).sum(axis=1) / mask.sum(axis=1)
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms[norms == 0] = 1e-12
        return (vectors / norms).astype(np.float32)


class OllamaEmbeddingFunction:
    """Embeddings computed by an Ollama server."""

    def __init__(
        self,
        url: str = "http://localhost:11434",
        model_name: str = "chroma/all-minilm-l6-v2-f32",
        timeout: int = 60,
    ) -> None:
        from ollama import Client

        self.model_name = model_name
        # Older configurations name the API endpoint instead of the server
        self._client = Client(host=url.removesuffix("/api/embeddings"), timeout=timeout)

    def default_space(self) -> str:
        return "cosine"

    def index_identity(self) -> str:
        return f"ollama:{self.model_name}"

    def __call__(self, input: list[str]) -> np.ndarray:  # pylint: disable=redefined-builtin
        response = self._client.embed(model=self.model_name, input=list(input))
        return np.asarray(response["embeddings"], dtype=np.float32)


def embedding_resource_key(config) -> tuple[str, str]:
    """Identity of the shared embedding resource a project's config selects.

    Projects whose configs produce the same key share one embedding function
    instance, so they also share its outage/probe/retry state in the global
    indexing scheduler. The name and arguments are global-only config.
    """
    embedding_function = config["server"]["vectorSearch"]["embeddingFunction"]
    return (
        embedding_function["name"],
        json.dumps(embedding_function["arguments"], sort_keys=True, default=str),
    )


def index_identity(config, function) -> str:
    """Names the model whose vectors an index holds.

    The fallback is a hash because arguments may contain an API key, which
    must not be written to the index.
    """
    own_identity = getattr(function, "index_identity", None)
    if own_identity is not None:
        return own_identity()
    return hashlib.sha256(
        json.dumps(embedding_resource_key(config)).encode()
    ).hexdigest()


def _build_embedding_function(name: str, arguments: dict, role: str) -> Any:
    threads = INDEXING_ONNX_INTRA_OP_THREADS if role == INDEX_ROLE else None
    if name == "DefaultEmbeddingFunction":
        return MiniLMEmbeddingFunction(intra_op_threads=threads)
    if name == "ONNXMiniLM_L6_V2":
        return MiniLMEmbeddingFunction(
            **{"intra_op_threads": threads, "space": "cosine", **arguments}
        )
    if name == "OllamaEmbeddingFunction":
        return OllamaEmbeddingFunction(**arguments)
    if ":" in name:
        module_path, class_name = name.split(":", 1)
        return getattr(importlib.import_module(module_path), class_name)(**arguments)
    raise ValueError(
        f"Unknown embedding function {name!r}. SeaGOAT no longer includes ChromaDB: "
        "to keep using one of its embedding functions, install chromadb next to "
        "SeaGOAT and set server.vectorSearch.embeddingFunction.name to "
        f"'chromadb.utils.embedding_functions:{name}'."
    )


def get_embedding_function(config, role=INDEX_ROLE) -> Any:
    """One embedding function instance per (config embedding key, role).

    The indexing instance (role "index") embeds batches and probes; the
    query instance (role "query") embeds search texts. Each instance is
    built lazily the first time it is needed and shared by all projects
    whose configs produce the same key.
    """
    embedding_function = config["server"]["vectorSearch"]["embeddingFunction"]
    key = (embedding_resource_key(config), role)
    with _EMBEDDING_FUNCTION_LOCK:
        function = _EMBEDDING_FUNCTIONS.get(key)
        if function is None:
            function = _build_embedding_function(
                embedding_function["name"], embedding_function["arguments"], role
            )
            _EMBEDDING_FUNCTIONS[key] = function
        return function


def get_embedding_lock(config, role=INDEX_ROLE):
    """The lock serializing calls to one embedding function instance.

    User-configured embedding functions are not known to be thread-safe, so
    calls to the same instance take turns. Indexing and queries use
    different instances, so they never wait for each other.
    """
    key = (embedding_resource_key(config), role)
    with _EMBEDDING_FUNCTION_LOCK:
        lock = _EMBEDDING_LOCKS.get(key)
        if lock is None:
            lock = threading.Lock()
            _EMBEDDING_LOCKS[key] = lock
        return lock


def embed(function, lock, texts) -> np.ndarray:
    """One finite vector per text, or an EmbeddingError."""
    texts = list(texts)
    with lock:
        try:
            vectors = np.asarray(function(texts), dtype=np.float32)
            if vectors.ndim != 2 or len(vectors) != len(texts):
                raise ValueError(
                    f"expected {len(texts)} vectors, got an array of shape "
                    f"{vectors.shape}"
                )
            if not np.isfinite(vectors).all():
                raise ValueError("a vector contains NaN or infinity")
            return vectors
        except Exception as exc:
            raise EmbeddingError(
                f"Embedding failed for {len(texts)} documents: {exc}"
            ) from exc
