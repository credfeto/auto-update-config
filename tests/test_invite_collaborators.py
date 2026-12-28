# pylint: disable=missing-class-docstring
from update_repos import invite_collaborators


class TestInviteCollaborators:
    def test_puts_each_collaborator(self, recording_client):
        client, requests_seen = recording_client(201, {})
        invite_collaborators(client, "owner", "repo", ["alice", "bob"])
        paths = [request.url.path for request in requests_seen]
        assert any("alice" in p for p in paths)
        assert any("bob" in p for p in paths)

    def test_continues_on_failure(self, recording_client):
        client, requests_seen = recording_client(422, {"message": "error"})
        invite_collaborators(client, "owner", "repo", ["alice", "bob"])
        assert len(requests_seen) == 2
