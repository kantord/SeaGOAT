"""Find out how far a running server is with indexing."""

import requests


def fully_analyzed(server, repo) -> bool:
    stats = requests.post(
        f"{server}/status",
        json={"repoPath": repo.working_dir},
        timeout=30,
    ).json()["stats"]
    # Before indexing starts nothing is unanalyzed yet either, so also
    # require that something was analyzed
    chunks = stats["chunks"]
    return (
        chunks["analyzed"] > 0
        and chunks["unanalyzed"] == 0
        and stats["queue"]["size"] == 0
    )
