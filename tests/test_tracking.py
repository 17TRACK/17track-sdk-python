from __future__ import annotations

from tests.utils import assert_matches_type
from api17track import Client
from api17track.models import *  # noqa: F401,F403


class TestTracking:
    def test_method_list(self, client: Client) -> None:
        result = client.tracking.list()
        assert_matches_type(TrackListResponse, result, path=["response"])

    def test_method_list_with_all_params(self, client: Client) -> None:
        result = client.tracking.list(number="x", carrier=0, data_origin="Api", package_status="NotFound", register_time_from="x", register_time_to="x", tracking_status="Tracking", sync_status=True, track_time_from="x", track_time_to="x", push_time_from="x", push_time_to="x", push_status="NotPushed", push_status_code=0, stop_track_time_from="x", stop_track_time_to="x", page_no=0, order_by="RegisterTimeAsc")
        assert_matches_type(TrackListResponse, result, path=["response"])

    def test_method_delete(self, client: Client) -> None:
        result = client.tracking.delete([{"number": "x"}])
        assert_matches_type(BatchOperationResponse, result, path=["response"])

    def test_method_change_carrier(self, client: Client) -> None:
        result = client.tracking.change_carrier([{"number": "x", "carrier_new": 0}])
        assert_matches_type(ChangeCarrierResponse, result, path=["response"])

    def test_method_change_info(self, client: Client) -> None:
        result = client.tracking.change_info([{"number": "x", "items": {}}])
        assert_matches_type(BatchOperationResponse, result, path=["response"])

    def test_method_get_info(self, client: Client) -> None:
        result = client.tracking.get_info([{"number": "x"}])
        assert_matches_type(TrackInfoResponse, result, path=["response"])

    def test_method_get_real_time_info(self, client: Client) -> None:
        result = client.tracking.get_real_time_info([{"number": "x"}])
        assert_matches_type(TrackInfoResponse, result, path=["response"])

    def test_method_push(self, client: Client) -> None:
        result = client.tracking.push([{"number": "x"}])
        assert_matches_type(BatchOperationResponse, result, path=["response"])

    def test_method_register(self, client: Client) -> None:
        result = client.tracking.register([{"number": "x"}])
        assert_matches_type(RegisterResponse, result, path=["response"])

    def test_method_retrack(self, client: Client) -> None:
        result = client.tracking.retrack([{"number": "x"}])
        assert_matches_type(BatchOperationResponse, result, path=["response"])

    def test_method_stop(self, client: Client) -> None:
        result = client.tracking.stop([{"number": "x"}])
        assert_matches_type(BatchOperationResponse, result, path=["response"])
