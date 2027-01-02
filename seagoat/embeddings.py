"""Turning text into vectors: the built-in models and the configured embedder.

An embedding function is any callable that takes a list of texts and returns
one vector per text. It may also define ``index_identity()``, a string naming
the model: vectors made under the same identity can be compared. Without it, a
hash of the configuration is used, so any change to the configured name or
arguments embeds the code again.
"""

import hashlib
import importlib
import json
import logging
import os
import threading
from functools import cached_property
from typing import Any

import numpy as np

from seagoat.utils.paths import get_cache_dir

logger = logging.getLogger(__name__)

# "index" is for batch writes and probes, "query" for search texts
INDEX_ROLE = "index"
QUERY_ROLE = "query"

_EMBEDDERS_LOCK = threading.Lock()
_EMBEDDERS: dict[tuple, "Embedder"] = {}  # (embedding_resource_key, role) -> embedder

# The built-in model uses every CPU core while embedding. The indexing
# instance is capped to half the cores so queries keep the rest for
# themselves instead of competing with the indexing lane for CPU.
INDEXING_THREADS = max(1, (os.cpu_count() or 2) // 2)


_DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
# The same model with 8-bit numbers, published by its authors: faster on a CPU
# and a quarter of the size. Despite its name, this file is the same as the one
# for x86 processors. GPUs can't run most of it, so they use the normal model.
_COMPRESSED_MODEL = "seagoat/all-MiniLM-L6-v2-int8"
_COMPRESSED_MODEL_FILE = "onnx/model_qint8_arm64.onnx"
_COMPRESSED_MODEL_LOCK = threading.Lock()


class EmbeddingError(RuntimeError):
    """Raised when the configured embedding function itself fails.

    Storage errors are deliberately NOT wrapped in this type, so the indexing
    worker can recover from them separately.
    """


def _register_compressed_model() -> None:
    """Tell FastEmbed about the compressed model, which is not on its own list."""
    from fastembed import TextEmbedding
    from fastembed.common.model_description import ModelSource, PoolingType

    with _COMPRESSED_MODEL_LOCK:
        known_models = TextEmbedding.list_supported_models()
        if any(model["model"] == _COMPRESSED_MODEL for model in known_models):
            return
        TextEmbedding.add_custom_model(
            _COMPRESSED_MODEL,
            pooling=PoolingType.MEAN,
            normalization=True,
            sources=ModelSource(hf=_DEFAULT_MODEL),
            dim=384,
            model_file=_COMPRESSED_MODEL_FILE,
        )


class FastEmbedEmbeddingFunction:
    """A model that FastEmbed downloads once and runs on this computer.

    Unless ``providers`` says otherwise, it runs on an NVIDIA GPU if the installed
    ONNX Runtime supports one and it works, and on the CPU if not. The default
    model is compressed on the CPU, unless ``providers`` is set.
    """

    def __init__(
        self,
        model_name: str = _DEFAULT_MODEL,
        providers: list[str] | None = None,
        threads: int | None = None,
    ) -> None:
        self._model_name = model_name
        self._providers = providers
        self._threads = threads

    def index_identity(self) -> str:
        # Also for the compressed model: its vectors are close enough to compare
        # with the normal one's, so a GPU that breaks does not change the index
        return f"fastembed:{self._model_name}"

    @cached_property
    def _model(self) -> Any:
        """Created by the first call, because this can download the model."""
        import onnxruntime

        model = None
        if (
            self._providers is None
            and "CUDAExecutionProvider" in onnxruntime.get_available_providers()
        ):
            try:
                model = self._load_model(None)
                # Some problems only show when the GPU has to do something
                list(model.embed(["probe"]))
            except Exception:
                logger.warning(
                    "The GPU could not run the embedding model, using the CPU instead.",
                    exc_info=True,
                )
                model = self._load_cpu_model()
        if model is None:
            model = (
                self._load_cpu_model()
                if self._providers is None
                else self._load_model(self._providers)
            )
        logger.info(
            "The embedding model runs with %s.", model.model.model.get_providers()[0]
        )
        return model

    def _load_cpu_model(self) -> Any:
        model_name = self._model_name
        if model_name == _DEFAULT_MODEL:
            _register_compressed_model()
            model_name = _COMPRESSED_MODEL
        return self._load_model(["CPUExecutionProvider"], model_name)

    def _load_model(
        self, providers: list[str] | None, model_name: str | None = None
    ) -> Any:
        from fastembed import TextEmbedding

        return TextEmbedding(
            model_name or self._model_name,
            # FastEmbed's own default is a temporary folder
            cache_dir=os.environ.get("FASTEMBED_CACHE_PATH")
            or str(get_cache_dir() / "models"),
            providers=providers,
            threads=self._threads,
        )

    def __call__(self, input: list[str]) -> np.ndarray:  # pylint: disable=redefined-builtin
        return np.stack(list(self._model.embed(list(input))))


class OllamaEmbeddingFunction:
    """Embeddings computed by an Ollama server."""

    def __init__(
        self,
        url: str = "http://localhost:11434",
        model_name: str = "all-minilm:l6-v2",
        timeout: int = 60,
    ) -> None:
        from ollama import Client

        self.model_name = model_name
        # Older configurations name the API endpoint instead of the server
        self._client = Client(host=url.removesuffix("/api/embeddings"), timeout=timeout)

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


def _build_embedding_function(name: str, arguments: dict, role: str) -> Any:
    if name in ("DefaultEmbeddingFunction", "FastEmbedEmbeddingFunction"):
        threads = INDEXING_THREADS if role == INDEX_ROLE else None
        return FastEmbedEmbeddingFunction(**{"threads": threads, **arguments})
    if name == "OllamaEmbeddingFunction":
        return OllamaEmbeddingFunction(**arguments)
    if ":" in name:
        # Every project that indexes also queries, so one role is enough
        if role == INDEX_ROLE:
            logger.warning(
                "The embedding function %r is a custom Python class. These are "
                "deprecated and will stop working in a future major version: use "
                "FastEmbedEmbeddingFunction or OllamaEmbeddingFunction instead.",
                name,
            )
        module_path, class_name = name.split(":", 1)
        return getattr(importlib.import_module(module_path), class_name)(**arguments)
    raise ValueError(
        f"Unknown embedding function {name!r}. SeaGOAT no longer includes ChromaDB: "
        "use FastEmbedEmbeddingFunction, OllamaEmbeddingFunction or your own "
        "'module:Class'. To keep using one from ChromaDB, install chromadb next to "
        "SeaGOAT and set server.vectorSearch.embeddingFunction.name to "
        f"'chromadb.utils.embedding_functions:{name}'."
    )


class Embedder:
    """Makes the vectors of one model, ready to store and compare.

    Vectors are unit length, so the squared distance between two of them only
    depends on the angle between them: it is ``2 - 2 * cosine similarity``.

    ``identity`` names the model; vectors with different ones cannot be compared.
    """

    def __init__(self, function: Any, default_identity: str = "") -> None:
        self.identity: str = (
            function.index_identity()
            if hasattr(function, "index_identity")
            else default_identity
        )
        self._function = function
        # Configured embedding functions are not known to be thread-safe
        self._lock = threading.Lock()

    def embed(self, texts) -> np.ndarray:
        """One unit vector per text, or an EmbeddingError."""
        texts = list(texts)
        try:
            with self._lock:
                vectors = np.asarray(self._function(texts), dtype=np.float32)
            if vectors.ndim != 2 or len(vectors) != len(texts):
                raise ValueError(
                    f"expected {len(texts)} vectors, got an array of shape "
                    f"{vectors.shape}"
                )
            if not np.isfinite(vectors).all():
                raise ValueError("a vector contains NaN or infinity")
        except Exception as exc:
            raise EmbeddingError(
                f"Embedding failed for {len(texts)} documents: {exc}"
            ) from exc
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        return vectors / np.where(norms == 0, 1, norms)


def get_embedder(config, role=INDEX_ROLE) -> Embedder:
    """The process-wide embedder for a configuration and role.

    Projects with the same embedding configuration share it. Indexing and
    queries have different ones, so they never wait for each other.
    """
    embedding_function = config["server"]["vectorSearch"]["embeddingFunction"]
    resource_key = embedding_resource_key(config)
    key = (resource_key, role)
    with _EMBEDDERS_LOCK:
        if key not in _EMBEDDERS:
            function = _build_embedding_function(
                embedding_function["name"], embedding_function["arguments"], role
            )
            # Hashed, because the arguments may contain an API key
            hashed_key = hashlib.sha256(json.dumps(resource_key).encode()).hexdigest()
            _EMBEDDERS[key] = Embedder(function, default_identity=hashed_key)
        return _EMBEDDERS[key]
