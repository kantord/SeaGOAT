import subprocess

import yaml

from tests.conftest import (
    BASELINE_GLOBAL_CONFIG,
    SESSION_TEMP_DIR,
    _clean_instance_state,
    _delete_unkept_cache_entries,
    _kept_cache_folders,
    keep_cache_folder,
)


def _read_global_config():
    from seagoat.utils.config import GLOBAL_CONFIG_FILE

    with open(GLOBAL_CONFIG_FILE, encoding="utf-8") as file:
        return yaml.safe_load(file)


def _assert_baseline_global_config():
    assert _read_global_config() == BASELINE_GLOBAL_CONFIG


def test_cleanup_keeps_registered_folders_and_removes_the_rest(tmp_path):
    kept = tmp_path / "kept"
    kept.mkdir()
    (kept / "data").write_text("x")
    removed = tmp_path / "removed"
    removed.mkdir()
    (tmp_path / "stray-file").write_text("x")
    keep_cache_folder(kept)

    try:
        _delete_unkept_cache_entries(tmp_path)
    finally:
        # Registered folders live for the session; do not leave this temporary one behind
        _kept_cache_folders.discard(kept.resolve())

    assert sorted(path.name for path in tmp_path.iterdir()) == ["kept"]
    assert (kept / "data").exists()


def test_session_uses_its_own_cache_and_config_directories():
    from seagoat.utils.config import GLOBAL_CONFIG_FILE
    from seagoat.utils.server import (
        instance_file_path,
        repositories_file_path,
    )

    assert instance_file_path().is_relative_to(SESSION_TEMP_DIR)
    assert repositories_file_path().is_relative_to(SESSION_TEMP_DIR)
    assert GLOBAL_CONFIG_FILE.is_relative_to(SESSION_TEMP_DIR)


def test_clean_instance_state_removes_instance_and_repositories_and_writes_baseline_config():
    from seagoat.utils.config import GLOBAL_CONFIG_FILE
    from seagoat.utils.server import (
        instance_file_path,
        repositories_file_path,
    )

    instance_path = instance_file_path()
    repositories_path = repositories_file_path()
    for path in (instance_path, repositories_path):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}" if path == instance_path else "[]")
    GLOBAL_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    GLOBAL_CONFIG_FILE.write_text("server: {}\n")

    _clean_instance_state()

    assert not instance_path.exists()
    assert not repositories_path.exists()
    assert GLOBAL_CONFIG_FILE.exists()
    _assert_baseline_global_config()


def test_fake_repo_commit_ages_are_constant(repo_template, realistic_engine):
    """Commit ages (days_passed) are fixed constants, so they cannot drift.

    The MockRepo template is anchored at "now - 400 days" when the session
    builds it and add_fake_data makes 12 commits one day apart, so the
    youngest commit is 400 - 12 + 1 = 389 days old. realistic_repo.build()
    shifts every commit by one offset so its last commit is exactly
    YOUNGEST_COMMIT_AGE_DAYS before the current UTC date.
    """
    from seagoat.repository import parse_commit_info
    from tests.fixtures.realistic_repo import YOUNGEST_COMMIT_AGE_DAYS

    template_dir, _ = repo_template
    youngest_mock = subprocess.check_output(
        [
            "git",
            "-C",
            template_dir,
            "log",
            "-1",
            "--pretty=format:%h:::%ai:::%an <%ae>:::%s",
        ],
        text=True,
    )
    assert parse_commit_info(youngest_mock)[1] == 389

    youngest_real = subprocess.check_output(
        [
            "git",
            "-C",
            realistic_engine.path,
            "log",
            "-1",
            "--pretty=format:%h:::%ai:::%an <%ae>:::%s",
        ],
        text=True,
    )
    assert parse_commit_info(youngest_real)[1] == YOUNGEST_COMMIT_AGE_DAYS


def test_realistic_engine_uses_cached_embedding_function(realistic_engine):
    """The session engine must use the cached, not the real ONNX, embeddings.

    realistic_engine is session-scoped, so it is created before the autouse
    run_around_tests fixture writes the baseline global config. If the
    fixture does not write the baseline itself before building its Engine,
    the engine (when it is the first test of the session) keeps the real
    ONNX embedding function for the whole session, and snapshot tests
    and ranking-noise tests see different embeddings depending on test order.
    """
    from seagoat import embeddings
    from tests.fixtures.embedding_cache import CachedEmbeddingFunction

    index_key = (
        embeddings.embedding_resource_key(realistic_engine.config),
        embeddings.INDEX_ROLE,
    )
    embedding_function = embeddings._EMBEDDERS[index_key]._function

    assert not isinstance(embedding_function, embeddings.FastEmbedEmbeddingFunction)
    assert isinstance(embedding_function, CachedEmbeddingFunction)
