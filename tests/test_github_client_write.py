# pylint: disable=missing-class-docstring
import httpx
import pytest

WRITE_METHODS = ["patch", "put"]


class TestGitHubClientWrite:
    @pytest.mark.parametrize("method_name", WRITE_METHODS)
    def test_returns_parsed_json(self, recording_client, method_name):
        payload = {"full_name": "owner/repo"}
        client, _ = recording_client(200, payload)
        result = getattr(client, method_name)("/repos/owner/repo", {"has_issues": True})
        assert result == payload

    @pytest.mark.parametrize("method_name", WRITE_METHODS)
    def test_sends_matching_http_method(self, recording_client, method_name):
        client, requests_seen = recording_client(200, {})
        getattr(client, method_name)("/some/path", {"key": "value"})
        assert requests_seen[0].method == method_name.upper()

    @pytest.mark.parametrize("method_name", WRITE_METHODS)
    def test_raises_on_422(self, recording_client, method_name):
        client, _ = recording_client(422, {"message": "Unprocessable Entity"})
        with pytest.raises(httpx.HTTPStatusError):
            getattr(client, method_name)("/repos/owner/repo/branches/main/protection", {})
