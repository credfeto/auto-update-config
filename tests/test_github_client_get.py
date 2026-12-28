# pylint: disable=missing-class-docstring
import httpx
import pytest

from github_client import GITHUB_API_BASE_URL


class TestGitHubClientGet:
    def test_returns_parsed_json(self, recording_client):
        payload = {"id": 1, "name": "repo"}
        client, _ = recording_client(200, payload)
        result = client.get("/repos/owner/repo")
        assert result == payload

    def test_sends_to_correct_url(self, recording_client):
        client, requests_seen = recording_client(200, {})
        client.get("/repos/owner/repo")
        assert str(requests_seen[0].url) == f"{GITHUB_API_BASE_URL}/repos/owner/repo"

    def test_raises_on_4xx(self, recording_client):
        client, _ = recording_client(404, {"message": "Not Found"})
        with pytest.raises(httpx.HTTPStatusError):
            client.get("/repos/owner/nonexistent")
