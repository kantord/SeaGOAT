import os
import sys
from pathlib import Path

import click
import orjson
import requests
from packaging.version import Version
from yaspin import yaspin
from yaspin.spinners import Spinners

from seagoat import __version__
from seagoat.projects import NotAGitRepo, git_root
from seagoat.utils.cli_display import display_results
from seagoat.utils.config import get_config_values
from seagoat.utils.generative import enhance_results
from seagoat.utils.server import (
    NoInstanceRunning,
    instance_url,
    running_instance,
)

# Longer than the server's own task timeout (TASK_TIMEOUT_SECONDS, 120s), so a
# slow server answers with its own error first; the server may be remote
# (client.host), and without a timeout an unresponsive one hangs the CLI
SERVER_REQUEST_TIMEOUT_SECONDS = 150


class ExitCode:
    SERVER_NOT_RUNNING = 3
    SERVER_ERROR = 4
    NOT_A_GIT_REPO = 5


class IncompatibleServer(Exception):
    pass


def read_server_json(response):
    """The JSON body of a SeaGOAT server answer.

    A server of another SeaGOAT version may not have the route (404, 405) or may
    answer with something that is not JSON; that raises IncompatibleServer.
    """
    if response.status_code == 405:
        raise IncompatibleServer
    try:
        data = orjson.loads(response.text)
    except orjson.JSONDecodeError:
        raise IncompatibleServer from None
    if not isinstance(data, dict):
        raise IncompatibleServer
    return data


UPDATE_CHECK_TIMEOUT_SECONDS = 3


def warn_if_update_available():
    response = requests.get(
        "https://pypi.org/pypi/seagoat/json", timeout=UPDATE_CHECK_TIMEOUT_SECONDS
    )
    latest_version = orjson.loads(response.text)["info"]["version"]
    if Version(latest_version) > Version(__version__):
        click.echo(
            f"Warning: An updated version {latest_version} of SeaGOAT is available. You have {__version__}.",
            err=True,
        )


def display_accuracy_warning(server_address, repo_path):
    status_request_body = {}
    if repo_path is not None:
        status_request_body["repoPath"] = repo_path

    response = requests.post(
        f"{server_address}/status",
        json=status_request_body,
        timeout=SERVER_REQUEST_TIMEOUT_SECONDS,
    )
    response_data = read_server_json(response)
    try:
        accuracy = response_data["stats"]["accuracy"]["percentage"]
    except (KeyError, TypeError):
        raise IncompatibleServer from None

    if accuracy < 100:
        click.echo(
            click.style(
                "Warning: SeaGOAT is still analyzing your repository. "
                + f"The results displayed have an estimated accuracy of {accuracy}%",
                fg="red",
            ),
            err=True,
        )


def query_server(
    query, server_address, max_results, context_above, context_below, repo_path
):
    query_request_body = {
        "queryText": query,
        "limitClue": max_results,
        "contextAbove": context_above,
        "contextBelow": context_below,
    }
    if repo_path is not None:
        query_request_body["repoPath"] = repo_path

    response = requests.post(
        f"{server_address}/lines/query",
        json=query_request_body,
        headers={"Content-Type": "application/json"},
        timeout=SERVER_REQUEST_TIMEOUT_SECONDS,
    )

    response_data = read_server_json(response)

    if "error" in response_data:
        click.echo(response_data["error"]["message"], err=True)
        sys.exit(ExitCode.SERVER_ERROR)

    response.raise_for_status()

    if "results" not in response_data:
        raise IncompatibleServer
    return response_data["results"]


def rewrite_full_paths_to_use_local_path(repo_path, results):
    return [
        {
            **result,
            "fullPath": str((Path(repo_path) / result["path"]).expanduser().resolve()),
        }
        for result in results
    ]


def remove_results_from_unavailable_files(results):
    return [result for result in results if Path(result["fullPath"]).exists()]


@click.command()
@click.argument("query")
@click.argument("repo_path", required=False, default=os.getcwd())
@click.option(
    "--no-color",
    is_flag=True,
    help="Disable formatting. Automatically enabled when part of a bash pipeline.",
)
@click.option(
    "--vimgrep",
    is_flag=True,
    help="Use a vimgrep compatible output format.",
)
@click.option(
    "-l",
    "--max-results",
    type=int,
    default=None,
    help="Limit the number of result lines",
)
@click.option(
    "-B",
    "--context-above",
    type=int,
    default=None,
    help="Include this many lines of context before each result",
)
@click.option(
    "-A",
    "--context-below",
    type=int,
    default=None,
    help="Include this many lines of context after each result",
)
@click.option(
    "-C",
    "--context",
    type=int,
    default=None,
    help="Include this many lines of context after and before each result",
)
@click.option(
    "-r",
    "--reverse",
    is_flag=True,
    default=False,
    help="Display results in the opposite order, with the most relevant at the bottom.",
)
@click.option(
    "-g",
    "--generative",
    is_flag=True,
    default=False,
    help="Use a generative model to enhance results",
)
@click.version_option(version=__version__, prog_name="seagoat")
def seagoat(
    query,
    repo_path,
    no_color,
    max_results,
    context_above,
    context_below,
    context,
    vimgrep,
    reverse: bool,
    generative: bool,
):
    """
    Query your codebase for your QUERY in the Git repository REPO_PATH.
    Your query can contain keywords, regular expression patterns,
    or a description of what you are looking for.

    When REPO_PATH is not specified, the current working directory is
    assumed to be the repository path.

    In order to use seagoat in your repository, you need to run a server
    that will analyze your codebase. Check seagoat-server --help for more details.
    """
    config = get_config_values(Path(repo_path))
    spinner = yaspin(Spinners.dots, text="Generating response...", stream=sys.stderr)
    spinner.start()
    server_address = None

    try:
        if config["client"]["host"] is None:
            # Resolve the repository root on the client (in the user's own
            # directory). The server only matches roots exactly, and local
            # paths must be rebuilt against the root too when running from a
            # subdirectory. When the path is not in a Git repository there is
            # nothing the server could ever serve, so fail before suggesting
            # to start one.
            try:
                local_repo_path = git_root(repo_path)
            except NotAGitRepo:
                spinner.fail("✖")
                click.echo(f"{repo_path} is not inside a Git repository", err=True)
                sys.exit(ExitCode.NOT_A_GIT_REPO)
            running = running_instance()
            if running is None:
                raise NoInstanceRunning
            server_address = instance_url(running[0])
            repo_path_for_server = local_repo_path
        else:
            server_address = config["client"]["host"]
            repo_path_for_server = None
            # Display results relative to the directory the user ran the
            # command from; the remote server's paths are not local.
            local_repo_path = repo_path

        if context is not None:
            context_above = context
            context_below = context

        results = query_server(
            query,
            server_address,
            max_results,
            context_above if context_above is not None else 3,
            context_below if context_below is not None else 3,
            repo_path_for_server,
        )

        results = rewrite_full_paths_to_use_local_path(local_repo_path, results)
        received_count = len(results)
        results = remove_results_from_unavailable_files(results)
        missing_remote_files = (
            repo_path_for_server is None and len(results) < received_count
        )
        if reverse or generative:
            results = reversed(results)

        if generative:
            if reverse:
                click.echo("--reverse has no effect when using --generative", err=True)

            results = enhance_results(query, results, spinner, config)

        spinner.ok("✔")
        if missing_remote_files:
            click.echo(
                "Warning: Some results were hidden because files are missing from your local checkout. "
                "Check that your checkout matches the repository the remote server indexed.",
                err=True,
            )
        color_enabled = os.isatty(0) and not no_color and not vimgrep

        display_results(results, max_results, color_enabled, vimgrep)

        try:
            display_accuracy_warning(server_address, repo_path_for_server)
        except requests.exceptions.RequestException:
            click.echo(
                "The accuracy of the results could not be checked because "
                "the server did not answer.",
                err=True,
            )
    except IncompatibleServer:
        spinner.fail("✖")
        click.echo(
            f"The SeaGOAT server at {server_address} does not understand this client "
            f"(client version {__version__}); use the same SeaGOAT version on both.",
            err=True,
        )
        sys.exit(ExitCode.SERVER_ERROR)
    except SystemExit:
        # query_server exits directly on a server-side error; stop the spinner
        # thread or the interpreter would wait for it forever on shutdown
        spinner.stop()
        raise
    except requests.exceptions.ReadTimeout:
        spinner.fail("✖")
        click.echo(
            f"The SeaGOAT server at {server_address} did not answer within "
            f"{SERVER_REQUEST_TIMEOUT_SECONDS} seconds and may be busy.",
            err=True,
        )
        sys.exit(ExitCode.SERVER_ERROR)
    except (requests.exceptions.RequestException, NoInstanceRunning):
        spinner.fail("✖")
        click.echo(
            f"The SeaGOAT server is not running. "
            f"Please start the server using the following command: "
            f"seagoat-server start {repo_path}",
            err=True,
        )
        sys.exit(ExitCode.SERVER_NOT_RUNNING)

    try:
        warn_if_update_available()
    except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
        click.echo(
            "Could not check for updates because the pypi.org API is not accessible",
            err=True,
        )
    except (requests.exceptions.RequestException, ValueError, KeyError, TypeError):
        # Unexpected responses from PyPI (errors, invalid JSON, a version
        # that cannot be parsed) must not fail the search that already ran
        click.echo("Could not check for updates", err=True)


if __name__ == "__main__":
    seagoat()
