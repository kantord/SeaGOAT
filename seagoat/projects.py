import os
import subprocess
import threading
from pathlib import Path
from typing import Any, NamedTuple

from seagoat.utils.config import get_config_values
from seagoat.utils.server import normalize_repo_path


class NotAGitRepo(Exception):
    pass


class UnknownProject(Exception):
    pass


class Project(NamedTuple):
    repo_path: str  # normalized repository root
    config: dict  # read once, when the project is created
    queue: Any  # whatever queue_factory returned


def find_repositories_in_directory(path: str) -> list[str]:
    """Return the git repository roots among the direct subdirectories of path.

    Only direct children are considered (no deeper search): a subdirectory is
    included exactly when it is itself a repository root.
    """
    try:
        children = [
            entry.path
            for entry in os.scandir(path)
            if entry.is_dir(follow_symlinks=False)
        ]
    except OSError:
        return []
    repositories = []
    for child in children:
        try:
            root = git_root(child)
        except NotAGitRepo:
            continue
        if normalize_repo_path(root) == normalize_repo_path(child):
            repositories.append(root)
    return sorted(repositories, key=normalize_repo_path)


def git_root(path: str) -> str:
    try:
        output = subprocess.check_output(
            ["git", "-C", path, "rev-parse", "--show-toplevel"],
            stderr=subprocess.STDOUT,
            text=True,
        )
    except subprocess.CalledProcessError as error:
        raise NotAGitRepo(path) from error
    return output.strip()


def resolve_repo_path(path: str) -> str:
    """Return the repository root containing path, or path itself when path
    is not inside a git repository."""
    try:
        return git_root(path)
    except NotAGitRepo:
        return path


class Projects:
    def __init__(self, queue_factory, resolve=git_root):
        self._queue_factory = queue_factory
        self._resolve = resolve
        self._projects: dict[str, Project] = {}
        # Projects whose queue is still shutting down, guarded by the lock
        self._removing: set[str] = set()
        self._lock = threading.Condition()

    def get(self, repo_path) -> Project:
        root = self._resolve(repo_path)
        key = normalize_repo_path(root)
        with self._lock:
            # Never run two queues for one repository's index
            self._lock.wait_for(lambda: key not in self._removing)
            project = self._projects.get(key)
            if project is None:
                config = get_config_values(Path(key))
                queue = self._queue_factory(key, config)
                project = Project(repo_path=key, config=config, queue=queue)
                self._projects[key] = project
            return project

    def find(self, repo_path) -> Project:
        # For callers that may not create projects: creating one runs git in the
        # named directory, whose .git/config can run commands.
        key = normalize_repo_path(repo_path)
        try:
            return self._projects[key]
        except KeyError:
            raise UnknownProject(repo_path) from None

    def remove(self, repo_path) -> bool:
        """Stop serving a project: cancel its indexing and stop its queue.

        Queued indexing batches are dropped; a batch already running is
        waited for (its result is discarded), so nothing writes for the
        project after this returns. Returns whether the project existed.
        """
        key = normalize_repo_path(repo_path)
        with self._lock:
            self._lock.wait_for(lambda: key not in self._removing)
            project = self._projects.pop(key, None)
            if project is None:
                return False
            self._removing.add(key)
        try:
            shutdown = getattr(project.queue, "shutdown", None)
            if shutdown is not None:
                shutdown()
        finally:
            with self._lock:
                self._removing.discard(key)
                self._lock.notify_all()
        return True

    def repo_paths(self) -> list[str]:
        with self._lock:
            return list(self._projects.keys())
