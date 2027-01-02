import copy
from unittest.mock import MagicMock, patch

import numpy as np
import pytest

from seagoat import embeddings
from seagoat.embeddings import (
    INDEX_ROLE,
    QUERY_ROLE,
    Embedder,
    EmbeddingError,
    FastEmbedEmbeddingFunction,
    OllamaEmbeddingFunction,
    get_embedder,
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
    with patch.dict(embeddings._EMBEDDERS, clear=True):
        yield


def test_real_model_makes_the_committed_vectors():
    # The test suite's cache must hold what the default model really returns
    cache = CachedEmbeddingFunction()
    cache._load_cache()
    assert all(cache._key_for(text) in cache._index for text in SAMPLE_QUERIES)

    normal = FastEmbedEmbeddingFunction(providers=["CPUExecutionProvider"])
    made = normal(SAMPLE_QUERIES)

    assert made.dtype == np.float32
    np.testing.assert_allclose(made, np.stack(cache(SAMPLE_QUERIES)), atol=1e-5)


def test_instances_are_shared_per_configuration_and_role():
    default = get_embedder(_config(), INDEX_ROLE)

    assert get_embedder(_config(), INDEX_ROLE) is default
    assert get_embedder(_config(), QUERY_ROLE) is not default
    one = get_embedder(_config("OllamaEmbeddingFunction", model_name="one"))
    two = get_embedder(_config("OllamaEmbeddingFunction", model_name="two"))
    assert one is not two


def _created_models(config, role=INDEX_ROLE):
    """The arguments that FastEmbed gets when the embedder is first used."""
    with patch("fastembed.TextEmbedding") as model_class:
        model_class.return_value.embed.return_value = [np.ones(2)]
        get_embedder(config, role).embed(["a"])
    return model_class.call_args


@pytest.mark.parametrize(
    ("role", "threads"), [(INDEX_ROLE, embeddings.INDEXING_THREADS), (QUERY_ROLE, None)]
)
def test_only_the_indexing_model_has_limited_threads(role, threads):
    assert _created_models(_config(), role).kwargs["threads"] == threads


def test_fastembed_model_and_providers_can_be_chosen(monkeypatch, tmp_path):
    monkeypatch.delenv("FASTEMBED_CACHE_PATH")
    monkeypatch.setenv("SEAGOAT_CACHE_DIR", str(tmp_path))

    created = _created_models(
        _config("FastEmbedEmbeddingFunction", model_name="m", providers=["p"])
    )

    assert created.args == ("m",)
    assert created.kwargs["providers"] == ["p"]
    assert created.kwargs["cache_dir"] == str(tmp_path / "models")


def test_compressed_default_model_is_close_to_the_normal_one():
    # Both use the same index, so their vectors have to be comparable
    compressed = FastEmbedEmbeddingFunction()
    normal = FastEmbedEmbeddingFunction(providers=["CPUExecutionProvider"])

    similarities = (compressed(SAMPLE_QUERIES) * normal(SAMPLE_QUERIES)).sum(axis=1)

    assert similarities.min() > 0.95
    assert compressed.index_identity() == normal.index_identity()


@pytest.mark.parametrize(
    ("arguments", "model"),
    [
        ({}, embeddings._COMPRESSED_MODEL),
        ({"providers": ["CPUExecutionProvider"]}, embeddings._DEFAULT_MODEL),
        ({"model_name": "other"}, "other"),
    ],
)
def test_only_the_default_model_on_a_cpu_is_compressed(arguments, model):
    created = _created_models(_config("FastEmbedEmbeddingFunction", **arguments))

    assert created.args == (model,)


@pytest.mark.parametrize("fails_when", ["loading", "embedding"])
def test_broken_gpu_falls_back_to_the_cpu(fails_when, caplog):
    def create(model_name, providers, **_):
        broken = providers is None
        if broken and fails_when == "loading":
            raise RuntimeError("no such GPU")
        model = MagicMock()
        model.model.model.get_providers.return_value = providers
        model.embed.return_value = [np.ones(2)]
        if broken:
            model.embed.side_effect = RuntimeError("out of memory")
        return model

    with (
        patch("fastembed.TextEmbedding", side_effect=create),
        patch(
            "onnxruntime.get_available_providers",
            return_value=["CUDAExecutionProvider", "CPUExecutionProvider"],
        ),
        caplog.at_level("INFO"),
    ):
        assert FastEmbedEmbeddingFunction()(["a"]).tolist() == [[1, 1]]
        assert "using the CPU instead" in caplog.text
        assert "runs with CPUExecutionProvider" in caplog.text

        # A provider that was asked for is never replaced
        with (
            patch.object(
                FastEmbedEmbeddingFunction, "_load_model", side_effect=RuntimeError
            ) as load,
            pytest.raises(RuntimeError),
        ):
            FastEmbedEmbeddingFunction(providers=["CUDAExecutionProvider"])(["a"])
        load.assert_called_once_with(["CUDAExecutionProvider"])


class _Custom:
    def __init__(self, greeting="hello"):
        self.greeting = greeting


def test_custom_class_still_works_with_one_deprecation_warning(caplog):
    function = get_embedder(_config(f"{__name__}:_Custom", greeting="hi"))._function
    assert isinstance(function, _Custom)
    assert function.greeting == "hi"
    get_embedder(_config(f"{__name__}:_Custom", greeting="hi"), QUERY_ROLE)
    assert caplog.text.count("deprecated") == 1


def test_built_in_functions_are_not_deprecated(caplog):
    get_embedder(_config())
    get_embedder(_config("FastEmbedEmbeddingFunction", model_name="m"))
    assert caplog.text == ""


def test_unknown_function_explains_how_to_keep_using_chromadb():
    with pytest.raises(
        ValueError, match="chromadb.utils.embedding_functions:CohereEmbeddingFunction"
    ):
        get_embedder(_config("CohereEmbeddingFunction"))


def test_index_identity_follows_the_model_but_hides_arguments():
    def identity(config):
        return get_embedder(config).identity

    # The same model and vectors, however it is configured
    assert identity(_config()) == identity(
        _config("FastEmbedEmbeddingFunction", providers=["CPUExecutionProvider"])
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
        Embedder(lambda texts: vectors).embed(["a", "b"])


def test_vectors_are_made_unit_length():
    vectors = Embedder(lambda texts: [[3.0, 4.0], [0.0, 0.0]]).embed(["a", "b"])
    np.testing.assert_allclose(vectors, [[0.6, 0.8], [0.0, 0.0]])
