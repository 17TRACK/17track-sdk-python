from __future__ import annotations

from tests.utils import assert_matches_type
from api17track import Client
from api17track.models import *  # noqa: F401,F403


class TestAirCargo:
    def test_method_list(self, client: Client) -> None:
        result = client.air_cargo.list()
        assert_matches_type(AwbTrackListResponse, result, path=["response"])

    def test_method_list_with_all_params(self, client: Client) -> None:
        result = client.air_cargo.list(number="x", icao="x", register_time_from="x", register_time_to="x", track_time_from="x", track_time_to="x", tracking_status="Tracking", push_time_from="x", push_time_to="x", push_status="NotPushed", stop_track_time_from="x", stop_track_time_to="x", package_status="NotFound", order_by="RegisterTimeAsc", page_no=0)
        assert_matches_type(AwbTrackListResponse, result, path=["response"])

    def test_method_delete(self, client: Client) -> None:
        result = client.air_cargo.delete([{"number": "x"}])
        assert_matches_type(AwbBatchResponse, result, path=["response"])

    def test_method_get_info(self, client: Client) -> None:
        result = client.air_cargo.get_info([{"number": "x"}])
        assert_matches_type(AwbTrackInfoResponse, result, path=["response"])

    def test_method_push(self, client: Client) -> None:
        result = client.air_cargo.push([{"number": "x"}])
        assert_matches_type(AwbBatchResponse, result, path=["response"])

    def test_method_register(self, client: Client) -> None:
        result = client.air_cargo.register([{"number": "x"}])
        assert_matches_type(AwbBatchResponse, result, path=["response"])

    def test_method_retrack(self, client: Client) -> None:
        result = client.air_cargo.retrack([{"number": "x"}])
        assert_matches_type(AwbBatchResponse, result, path=["response"])

    def test_method_stop(self, client: Client) -> None:
        result = client.air_cargo.stop([{"number": "x"}])
        assert_matches_type(AwbBatchResponse, result, path=["response"])
