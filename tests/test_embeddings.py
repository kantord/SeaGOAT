import copy
import hashlib
import io
import tarfile
import threading
import time
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np
import pytest

from seagoat import embeddings
from seagoat.embeddings import (
    INDEX_ROLE,
    QUERY_ROLE,
    EmbeddingError,
    MiniLMEmbeddingFunction,
    OllamaEmbeddingFunction,
    embed,
    get_embedding_function,
    index_identity,
)
from seagoat.utils.config import DEFAULT_CONFIG
from tests.fixtures.embedding_cache import CachedEmbeddingFunction
from tests.fixtures.realistic_repo import SAMPLE_QUERIES


def _config(name="DefaultEmbeddingFunction", **arguments):
    config = copy.deepcopy(DEFAULT_CONFIG)
    config["server"]["vectorSearch"]["embeddingFunction"] = {
        "name": name,
        "arguments": arguments,
    }
    return config


@pytest.fixture(autouse=True)
def fresh_registry():
    with patch.dict(embeddings._EMBEDDING_FUNCTIONS, clear=True):
        yield


def test_real_model_makes_the_same_vectors_as_chromadb_did():
    # The committed cache was filled by ChromaDB's ONNXMiniLM_L6_V2, and
    # imported 1.x indexes hold its vectors. Repeated to need several batches.
    cache = CachedEmbeddingFunction()
    cache._load_cache()
    texts = SAMPLE_QUERIES * 12
    assert len(texts) > MiniLMEmbeddingFunction.BATCH_SIZE
    assert all(cache._key_for(text) in cache._index for text in SAMPLE_QUERIES)

    made = MiniLMEmbeddingFunction()(texts)

    assert made.dtype == np.float32
    np.testing.assert_allclose(made, np.stack(cache(texts)), atol=1e-5)


def test_instances_are_shared_per_configuration_and_role():
    default = get_embedding_function(_config(), INDEX_ROLE)

    assert get_embedding_function(_config(), INDEX_ROLE) is default
    assert get_embedding_function(_config(), QUERY_ROLE) is not default
    one = get_embedding_function(_config("OllamaEmbeddingFunction", model_name="one"))
    two = get_embedding_function(_config("OllamaEmbeddingFunction", model_name="two"))
    assert one is not two


@pytest.mark.parametrize("name", ["DefaultEmbeddingFunction", "ONNXMiniLM_L6_V2"])
def test_only_the_indexing_model_has_limited_threads(name):
    threads = {}
    for role in (INDEX_ROLE, QUERY_ROLE):
        function = get_embedding_function(_config(name), role)
        with patch("onnxruntime.InferenceSession") as session_class:
            _ = function._session
        options = session_class.call_args.kwargs["sess_options"]
        threads[role] = options.intra_op_num_threads

    # 0 lets ONNX Runtime use every core
    assert threads == {
        INDEX_ROLE: embeddings.INDEXING_ONNX_INTRA_OP_THREADS,
        QUERY_ROLE: 0,
    }


def test_execution_providers_can_be_chosen():
    config = _config("ONNXMiniLM_L6_V2", preferred_providers=["CPUExecutionProvider"])
    with patch("onnxruntime.InferenceSession") as session_class:
        _ = get_embedding_function(config)._session
    assert session_class.call_args.kwargs["providers"] == ["CPUExecutionProvider"]

    config = _config("ONNXMiniLM_L6_V2", preferred_providers=["NoSuchProvider"])
    with pytest.raises(ValueError, match="preferred_providers"):
        _ = get_embedding_function(config)._session


class _Custom:
    def __init__(self, greeting="hello"):
        self.greeting = greeting


def test_imports_embedding_function_from_module_and_class():
    function = get_embedding_function(_config(f"{__name__}:_Custom", greeting="hi"))
    assert isinstance(function, _Custom)
    assert function.greeting == "hi"


def test_unknown_function_explains_how_to_keep_using_chromadb():
    with pytest.raises(
        ValueError, match="chromadb.utils.embedding_functions:CohereEmbeddingFunction"
    ):
        get_embedding_function(_config("CohereEmbeddingFunction"))


def test_index_identity_follows_the_model_but_hides_arguments():
    def identity(config):
        return index_identity(config, get_embedding_function(config))

    # The same model and vectors, however it is configured
    assert identity(_config()) == identity(
        _config("ONNXMiniLM_L6_V2", preferred_providers=["CPUExecutionProvider"])
    )
    assert identity(
        _config("OllamaEmbeddingFunction", model_name="a", url="http://x")
    ) == identity(_config("OllamaEmbeddingFunction", model_name="a"))
    assert identity(_config("OllamaEmbeddingFunction", model_name="a")) != identity(
        _config("OllamaEmbeddingFunction", model_name="b")
    )
    custom = identity(_config(f"{__name__}:_Custom", greeting="secret-key"))
    assert custom != identity(_config(f"{__name__}:_Custom", greeting="other"))
    assert "secret-key" not in custom


def test_ollama_function_sends_texts_to_the_configured_server():
    with patch("ollama.Client") as client_class:
        client_class.return_value.embed.return_value = {"embeddings": [[1, 2], [3, 4]]}
        function = OllamaEmbeddingFunction(
            url="http://localhost:1/api/embeddings", model_name="m"
        )
        vectors = function(["a", "b"])

    client_class.assert_called_once_with(host="http://localhost:1", timeout=60)
    client_class.return_value.embed.assert_called_once_with(model="m", input=["a", "b"])
    assert vectors.tolist() == [[1, 2], [3, 4]]


@pytest.mark.parametrize(
    "vectors",
    [[[1.0, 2.0]], [1.0, 2.0], [[1.0], [float("nan")]], [[1.0], [1.0, 2.0]]],
    ids=["too few", "one-dimensional", "NaN", "uneven"],
)
def test_unusable_vectors_are_embedding_errors(vectors):
    with pytest.raises(EmbeddingError):
        embed(lambda texts: vectors, threading.Lock(), ["a", "b"])


@pytest.fixture
def model_archive(tmp_path, monkeypatch):
    """A fake model that downloads into an empty folder; counts downloads."""
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for name in MiniLMEmbeddingFunction.MODEL_FILES:
            member = tarfile.TarInfo(f"onnx/{name}")
            member.size = len(name)
            tar.addfile(member, io.BytesIO(name.encode()))
    data = buffer.getvalue()
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.setattr(
        MiniLMEmbeddingFunction, "DOWNLOAD_SHA256", hashlib.sha256(data).hexdigest()
    )
    response = MagicMock(headers={"content-length": str(len(data))})
    response.__enter__.return_value = response

    def content(chunk_size):
        time.sleep(0.05)
        yield data

    response.iter_content.side_effect = content
    with patch.object(embeddings.requests, "get", return_value=response) as get:
        yield get


def test_model_is_downloaded_once_by_overlapping_first_calls(model_archive):
    threads = [
        threading.Thread(target=MiniLMEmbeddingFunction.ensure_downloaded)
        for _ in range(3)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(10)

    assert model_archive.call_count == 1
    folder = MiniLMEmbeddingFunction.model_folder()
    for name in MiniLMEmbeddingFunction.MODEL_FILES:
        assert (folder / name).read_text() == name
    # The downloaded archive is not left behind
    assert {path.name for path in folder.parent.iterdir()} <= {
        "onnx",
        "seagoat-download.lock",
    }


def test_changed_download_is_rejected(model_archive, monkeypatch):
    monkeypatch.setattr(MiniLMEmbeddingFunction, "DOWNLOAD_SHA256", "0" * 64)
    with pytest.raises(RuntimeError, match="SHA-256"):
        MiniLMEmbeddingFunction.ensure_downloaded()
    assert list(MiniLMEmbeddingFunction.model_folder().iterdir()) == []
