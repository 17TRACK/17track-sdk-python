from __future__ import annotations

from tests.utils import assert_matches_type
from api17track import Client
from api17track.models import *  # noqa: F401,F403


class TestTracking:
    def test_method_list(self, client: Client) -> None:
        result = client.tracking.list()
        assert_matches_type(TrackListResponseV1, result, path=["response"])

    def test_method_list_with_all_params(self, client: Client) -> None:
        result = client.tracking.list(number="x", carrier=0, register_time_from="x", register_time_to="x", tracking_time_from="x", tracking_time_to="x", push_time_from="x", push_time_to="x", push_state=0, stop_time_from="x", stop_time_to="x", package_state=0, tracking_state=0, page_no=0)
        assert_matches_type(TrackListResponseV1, result, path=["response"])

    def test_method_delete(self, client: Client) -> None:
        result = client.tracking.delete([{"number": "x", "carrier": 0}])
        assert_matches_type(BatchResponseV1, result, path=["response"])

    def test_method_change_carrier(self, client: Client) -> None:
        result = client.tracking.change_carrier([{"number": "x", "carrier_new": 0}])
        assert_matches_type(BatchResponseV1, result, path=["response"])

    def test_method_change_info(self, client: Client) -> None:
        result = client.tracking.change_info(number="x", items={})
        assert_matches_type(BatchResponseV1, result, path=["response"])

    def test_method_change_info_with_all_params(self, client: Client) -> None:
        result = client.tracking.change_info(number="x", items={"tag": "x", "param": "x"}, carrier=0)
        assert_matches_type(BatchResponseV1, result, path=["response"])

    def test_method_get_info(self, client: Client) -> None:
        result = client.tracking.get_info([{"number": "x"}])
        assert_matches_type(TrackInfoResponseV1, result, path=["response"])

    def test_method_push(self, client: Client) -> None:
        result = client.tracking.push([{"number": "x"}])
        assert_matches_type(BatchResponseV1, result, path=["response"])

    def test_method_register(self, client: Client) -> None:
        result = client.tracking.register([{"number": "x"}])
        assert_matches_type(RegisterResponseV1, result, path=["response"])

    def test_method_retrack(self, client: Client) -> None:
        result = client.tracking.retrack([{"number": "x"}])
        assert_matches_type(BatchResponseV1, result, path=["response"])

    def test_method_stop(self, client: Client) -> None:
        result = client.tracking.stop([{"number": "x"}])
        assert_matches_type(BatchResponseV1, result, path=["response"])
