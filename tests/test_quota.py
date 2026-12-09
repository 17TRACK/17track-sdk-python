from __future__ import annotations

from tests.utils import assert_matches_type
from api17track import Client
from api17track.models import *  # noqa: F401,F403


class TestQuota:
    def test_method_get(self, client: Client) -> None:
        result = client.quota.get()
        assert_matches_type(QuotaResponse, result, path=["response"])
