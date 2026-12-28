"""Shared pytest fixtures."""

import httpx
import pytest

from github_client import GitHubClient


@pytest.fixture(name="recording_client")
def fixture_recording_client():
    """Build a client answering every request with a status code and JSON payload, and the requests it receives."""

    def build(status_code: int, payload: dict) -> tuple[GitHubClient, list[httpx.Request]]:
        requests_seen: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests_seen.append(request)
            return httpx.Response(status_code, json=payload)

        http = httpx.Client(transport=httpx.MockTransport(handler))
        return GitHubClient("testuser", "testtoken", http_client=http), requests_seen

    return build
