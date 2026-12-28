# pylint: disable=missing-class-docstring
import json

from update_repos import update_repo_settings


class TestUpdateRepoSettings:
    def test_patches_the_repository(self, recording_client):
        client, requests_seen = recording_client(200, {})
        update_repo_settings(client, "owner", "repo")
        assert [(request.method, request.url.path) for request in requests_seen] == [("PATCH", "/repos/owner/repo")]

    def test_enables_auto_merge_and_disables_squash_merge(self, recording_client):
        client, requests_seen = recording_client(200, {})
        update_repo_settings(client, "owner", "repo")
        sent = json.loads(requests_seen[0].content)
        assert sent["allow_auto_merge"] is True
        assert sent["allow_squash_merge"] is False
