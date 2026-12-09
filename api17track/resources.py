from __future__ import annotations

import asyncio
from typing import Optional

from ._transport import Transport, decode
from .models import *  # noqa: F401,F403


class AirCargoResource:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(self, *, number: Optional[str] = None, icao: Optional[str] = None, register_time_from: Optional[str] = None, register_time_to: Optional[str] = None, track_time_from: Optional[str] = None, track_time_to: Optional[str] = None, tracking_status: Optional[TrackListQueryTrackingStatus] = None, push_time_from: Optional[str] = None, push_time_to: Optional[str] = None, push_status: Optional[TrackListQueryPushStatus] = None, stop_track_time_from: Optional[str] = None, stop_track_time_to: Optional[str] = None, package_status: Optional[AwbTrackListQueryPackageStatus] = None, order_by: Optional[TrackListQueryOrderBy] = None, page_no: Optional[int] = None) -> AwbTrackListResponse:
        return decode(AwbTrackListResponse, self._transport.request("POST", "/awb/v2/gettracklist", body={"number": number, "icao": icao, "register_time_from": register_time_from, "register_time_to": register_time_to, "track_time_from": track_time_from, "track_time_to": track_time_to, "tracking_status": tracking_status, "push_time_from": push_time_from, "push_time_to": push_time_to, "push_status": push_status, "stop_track_time_from": stop_track_time_from, "stop_track_time_to": stop_track_time_to, "package_status": package_status, "order_by": order_by, "page_no": page_no}))

    def delete(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return decode(AwbBatchResponse, self._transport.request("POST", "/awb/v2/deletetrack", body=body))

    def get_info(self, body: list[AwbNumberRef]) -> AwbTrackInfoResponse:
        return decode(AwbTrackInfoResponse, self._transport.request("POST", "/awb/v2/gettrackinfo", body=body))

    def push(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return decode(AwbBatchResponse, self._transport.request("POST", "/awb/v2/push", body=body))

    def register(self, body: list[AwbRegisterItem]) -> AwbBatchResponse:
        return decode(AwbBatchResponse, self._transport.request("POST", "/awb/v2/register", body=body))

    def retrack(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return decode(AwbBatchResponse, self._transport.request("POST", "/awb/v2/retrack", body=body))

    def stop(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return decode(AwbBatchResponse, self._transport.request("POST", "/awb/v2/stoptrack", body=body))


class QuotaResource:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(self) -> QuotaResponse:
        return decode(QuotaResponse, self._transport.request("POST", "/getquota"))


class TrackingResource:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(self, *, number: Optional[str] = None, carrier: Optional[int] = None, data_origin: Optional[TrackListQueryDataOrigin] = None, package_status: Optional[LatestStatusStatus] = None, register_time_from: Optional[str] = None, register_time_to: Optional[str] = None, tracking_status: Optional[TrackListQueryTrackingStatus] = None, sync_status: Optional[bool] = None, track_time_from: Optional[str] = None, track_time_to: Optional[str] = None, push_time_from: Optional[str] = None, push_time_to: Optional[str] = None, push_status: Optional[TrackListQueryPushStatus] = None, push_status_code: Optional[int] = None, stop_track_time_from: Optional[str] = None, stop_track_time_to: Optional[str] = None, page_no: Optional[int] = None, order_by: Optional[TrackListQueryOrderBy] = None) -> TrackListResponse:
        return decode(TrackListResponse, self._transport.request("POST", "/gettracklist", body={"number": number, "carrier": carrier, "data_origin": data_origin, "package_status": package_status, "register_time_from": register_time_from, "register_time_to": register_time_to, "tracking_status": tracking_status, "sync_status": sync_status, "track_time_from": track_time_from, "track_time_to": track_time_to, "push_time_from": push_time_from, "push_time_to": push_time_to, "push_status": push_status, "push_status_code": push_status_code, "stop_track_time_from": stop_track_time_from, "stop_track_time_to": stop_track_time_to, "page_no": page_no, "order_by": order_by}))

    def delete(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return decode(BatchOperationResponse, self._transport.request("POST", "/deletetrack", body=body))

    def change_carrier(self, body: list[ChangeCarrierItem]) -> ChangeCarrierResponse:
        return decode(ChangeCarrierResponse, self._transport.request("POST", "/changecarrier", body=body))

    def change_info(self, body: list[ChangeInfoItem]) -> BatchOperationResponse:
        return decode(BatchOperationResponse, self._transport.request("POST", "/changeinfo", body=body))

    def get_info(self, body: list[TrackNumberRef]) -> TrackInfoResponse:
        return decode(TrackInfoResponse, self._transport.request("POST", "/gettrackinfo", body=body))

    def get_real_time_info(self, body: list[RealTimeTrackItem]) -> TrackInfoResponse:
        return decode(TrackInfoResponse, self._transport.request("POST", "/getRealTimeTrackInfo", body=body))

    def push(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return decode(BatchOperationResponse, self._transport.request("POST", "/push", body=body))

    def register(self, body: list[RegisterItem]) -> RegisterResponse:
        return decode(RegisterResponse, self._transport.request("POST", "/register", body=body))

    def retrack(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return decode(BatchOperationResponse, self._transport.request("POST", "/retrack", body=body))

    def stop(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return decode(BatchOperationResponse, self._transport.request("POST", "/stoptrack", body=body))


class AsyncAirCargoResource:
    def __init__(self, transport: Transport) -> None:
        self._sync = AirCargoResource(transport)

    async def list(self, *, number: Optional[str] = None, icao: Optional[str] = None, register_time_from: Optional[str] = None, register_time_to: Optional[str] = None, track_time_from: Optional[str] = None, track_time_to: Optional[str] = None, tracking_status: Optional[TrackListQueryTrackingStatus] = None, push_time_from: Optional[str] = None, push_time_to: Optional[str] = None, push_status: Optional[TrackListQueryPushStatus] = None, stop_track_time_from: Optional[str] = None, stop_track_time_to: Optional[str] = None, package_status: Optional[AwbTrackListQueryPackageStatus] = None, order_by: Optional[TrackListQueryOrderBy] = None, page_no: Optional[int] = None) -> AwbTrackListResponse:
        return await asyncio.to_thread(self._sync.list, number=number, icao=icao, register_time_from=register_time_from, register_time_to=register_time_to, track_time_from=track_time_from, track_time_to=track_time_to, tracking_status=tracking_status, push_time_from=push_time_from, push_time_to=push_time_to, push_status=push_status, stop_track_time_from=stop_track_time_from, stop_track_time_to=stop_track_time_to, package_status=package_status, order_by=order_by, page_no=page_no)

    async def delete(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return await asyncio.to_thread(self._sync.delete, body)

    async def get_info(self, body: list[AwbNumberRef]) -> AwbTrackInfoResponse:
        return await asyncio.to_thread(self._sync.get_info, body)

    async def push(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return await asyncio.to_thread(self._sync.push, body)

    async def register(self, body: list[AwbRegisterItem]) -> AwbBatchResponse:
        return await asyncio.to_thread(self._sync.register, body)

    async def retrack(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return await asyncio.to_thread(self._sync.retrack, body)

    async def stop(self, body: list[AwbNumberRef]) -> AwbBatchResponse:
        return await asyncio.to_thread(self._sync.stop, body)


class AsyncQuotaResource:
    def __init__(self, transport: Transport) -> None:
        self._sync = QuotaResource(transport)

    async def get(self) -> QuotaResponse:
        return await asyncio.to_thread(self._sync.get)


class AsyncTrackingResource:
    def __init__(self, transport: Transport) -> None:
        self._sync = TrackingResource(transport)

    async def list(self, *, number: Optional[str] = None, carrier: Optional[int] = None, data_origin: Optional[TrackListQueryDataOrigin] = None, package_status: Optional[LatestStatusStatus] = None, register_time_from: Optional[str] = None, register_time_to: Optional[str] = None, tracking_status: Optional[TrackListQueryTrackingStatus] = None, sync_status: Optional[bool] = None, track_time_from: Optional[str] = None, track_time_to: Optional[str] = None, push_time_from: Optional[str] = None, push_time_to: Optional[str] = None, push_status: Optional[TrackListQueryPushStatus] = None, push_status_code: Optional[int] = None, stop_track_time_from: Optional[str] = None, stop_track_time_to: Optional[str] = None, page_no: Optional[int] = None, order_by: Optional[TrackListQueryOrderBy] = None) -> TrackListResponse:
        return await asyncio.to_thread(self._sync.list, number=number, carrier=carrier, data_origin=data_origin, package_status=package_status, register_time_from=register_time_from, register_time_to=register_time_to, tracking_status=tracking_status, sync_status=sync_status, track_time_from=track_time_from, track_time_to=track_time_to, push_time_from=push_time_from, push_time_to=push_time_to, push_status=push_status, push_status_code=push_status_code, stop_track_time_from=stop_track_time_from, stop_track_time_to=stop_track_time_to, page_no=page_no, order_by=order_by)

    async def delete(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return await asyncio.to_thread(self._sync.delete, body)

    async def change_carrier(self, body: list[ChangeCarrierItem]) -> ChangeCarrierResponse:
        return await asyncio.to_thread(self._sync.change_carrier, body)

    async def change_info(self, body: list[ChangeInfoItem]) -> BatchOperationResponse:
        return await asyncio.to_thread(self._sync.change_info, body)

    async def get_info(self, body: list[TrackNumberRef]) -> TrackInfoResponse:
        return await asyncio.to_thread(self._sync.get_info, body)

    async def get_real_time_info(self, body: list[RealTimeTrackItem]) -> TrackInfoResponse:
        return await asyncio.to_thread(self._sync.get_real_time_info, body)

    async def push(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return await asyncio.to_thread(self._sync.push, body)

    async def register(self, body: list[RegisterItem]) -> RegisterResponse:
        return await asyncio.to_thread(self._sync.register, body)

    async def retrack(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return await asyncio.to_thread(self._sync.retrack, body)

    async def stop(self, body: list[TrackNumberRef]) -> BatchOperationResponse:
        return await asyncio.to_thread(self._sync.stop, body)
