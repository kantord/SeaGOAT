from json import dumps, loads
from threading import Thread
from wsgiref.simple_server import make_server

import pytest

from seagoat.utils.llm_provider import stream_chat


@pytest.mark.parametrize("provider", ["openai", "minimax"])
def test_openai_compatible_stream_over_http(provider):
    """Exercise the real SDK, including request serialization and SSE decoding."""
    received = []
    messages = [{"role": "user", "content": "Which files?"}]

    def endpoint(environ, start_response):
        body = loads(environ["wsgi.input"].read(int(environ["CONTENT_LENGTH"])))
        received.append(
            (
                environ["REQUEST_METHOD"],
                environ["PATH_INFO"],
                environ["HTTP_AUTHORIZATION"],
                body,
            )
        )
        start_response("200 OK", [("Content-Type", "text/event-stream")])
        chunk = {
            "id": "test",
            "created": 0,
            "model": "test-model",
            "object": "chat.completion.chunk",
        }
        for choices in (
            [{"index": 0, "delta": {"role": "assistant"}}],
            [{"index": 0, "delta": {"content": "src/"}}],
            [{"index": 0, "delta": {"content": "main.py"}}],
            [],
        ):
            yield ("data: " + dumps({**chunk, "choices": choices}) + "\n\n").encode()
        yield b"data: [DONE]\n\n"

    with make_server("127.0.0.1", 0, endpoint) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        try:
            config = {
                "generative": {
                    "provider": provider,
                    "model": "test-model",
                    "apiKey": "test-key",
                    "temperature": 0.42,
                    "baseUrl": f"http://127.0.0.1:{server.server_port}/v1",
                }
            }
            assert list(stream_chat(config, messages)) == ["src/", "main.py"]
        finally:
            server.shutdown()
            thread.join()

    (request,) = received
    method, path, authorization, body = request
    assert (method, path, authorization) == (
        "POST",
        "/v1/chat/completions",
        "Bearer test-key",
    )
    assert body["messages"] == messages
    assert body["model"] == "test-model"
    assert body["stream"] is True
    if provider == "minimax":
        assert body["temperature"] == 0.42
    else:
        assert "temperature" not in body
