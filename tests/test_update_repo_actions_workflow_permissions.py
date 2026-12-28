# pylint: disable=missing-class-docstring
import json

from update_repos import update_repo_actions_workflow_permissions


class TestUpdateRepoActionsWorkflowPermissions:
    def test_puts_workflow_permissions(self, recording_client):
        client, requests_seen = recording_client(200, {})
        update_repo_actions_workflow_permissions(client, "owner", "repo")
        assert requests_seen[0].method == "PUT"
        assert requests_seen[0].url.path == "/repos/owner/repo/actions/permissions/workflow"
        assert json.loads(requests_seen[0].content) == {"can_approve_pull_request_reviews": True}

    def test_continues_when_github_rejects_the_change(self, recording_client):
        client, requests_seen = recording_client(403, {"message": "Forbidden"})
        update_repo_actions_workflow_permissions(client, "owner", "repo")
        assert len(requests_seen) == 1
