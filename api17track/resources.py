from __future__ import annotations

import asyncio
from typing import Optional

from ._transport import Transport, decode
from .models import *  # noqa: F401,F403


class TrackingResource:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def list(self, *, number: Optional[str] = None, carrier: Optional[int] = None, register_time_from: Optional[str] = None, register_time_to: Optional[str] = None, tracking_time_from: Optional[str] = None, tracking_time_to: Optional[str] = None, push_time_from: Optional[str] = None, push_time_to: Optional[str] = None, push_state: Optional[TrackListQueryV1PushState] = None, stop_time_from: Optional[str] = None, stop_time_to: Optional[str] = None, package_state: Optional[TrackInfoResponseV1DataAcceptedItemTrackE] = None, tracking_state: Optional[TrackListQueryV1TrackingState] = None, page_no: Optional[int] = None) -> TrackListResponseV1:
        return decode(TrackListResponseV1, self._transport.request("POST", "/gettracklist", body={"number": number, "carrier": carrier, "register_time_from": register_time_from, "register_time_to": register_time_to, "tracking_time_from": tracking_time_from, "tracking_time_to": tracking_time_to, "push_time_from": push_time_from, "push_time_to": push_time_to, "push_state": push_state, "stop_time_from": stop_time_from, "stop_time_to": stop_time_to, "package_state": package_state, "tracking_state": tracking_state, "page_no": page_no}))

    def delete(self, body: list[DeleteTrackItemV1]) -> BatchResponseV1:
        return decode(BatchResponseV1, self._transport.request("POST", "/deleteTrack", body=body))

    def change_carrier(self, body: list[ChangeCarrierItemV1]) -> BatchResponseV1:
        return decode(BatchResponseV1, self._transport.request("POST", "/changecarrier", body=body))

    def change_info(self, *, number: str, carrier: Optional[int] = None, items: ChangeInfoItemV1Items) -> BatchResponseV1:
        return decode(BatchResponseV1, self._transport.request("POST", "/changeinfo", body={"number": number, "carrier": carrier, "items": items}))

    def get_info(self, body: list[TrackNumberRefV1]) -> TrackInfoResponseV1:
        return decode(TrackInfoResponseV1, self._transport.request("POST", "/gettrackinfo", body=body))

    def push(self, body: list[TrackNumberRefV1]) -> BatchResponseV1:
        return decode(BatchResponseV1, self._transport.request("POST", "/push", body=body))

    def register(self, body: list[RegisterItemV1]) -> RegisterResponseV1:
        return decode(RegisterResponseV1, self._transport.request("POST", "/register", body=body))

    def retrack(self, body: list[TrackNumberRefV1]) -> BatchResponseV1:
        return decode(BatchResponseV1, self._transport.request("POST", "/retrack", body=body))

    def stop(self, body: list[TrackNumberRefV1]) -> BatchResponseV1:
        return decode(BatchResponseV1, self._transport.request("POST", "/stoptrack", body=body))


class AsyncTrackingResource:
    def __init__(self, transport: Transport) -> None:
        self._sync = TrackingResource(transport)

    async def list(self, *, number: Optional[str] = None, carrier: Optional[int] = None, register_time_from: Optional[str] = None, register_time_to: Optional[str] = None, tracking_time_from: Optional[str] = None, tracking_time_to: Optional[str] = None, push_time_from: Optional[str] = None, push_time_to: Optional[str] = None, push_state: Optional[TrackListQueryV1PushState] = None, stop_time_from: Optional[str] = None, stop_time_to: Optional[str] = None, package_state: Optional[TrackInfoResponseV1DataAcceptedItemTrackE] = None, tracking_state: Optional[TrackListQueryV1TrackingState] = None, page_no: Optional[int] = None) -> TrackListResponseV1:
        return await asyncio.to_thread(self._sync.list, number=number, carrier=carrier, register_time_from=register_time_from, register_time_to=register_time_to, tracking_time_from=tracking_time_from, tracking_time_to=tracking_time_to, push_time_from=push_time_from, push_time_to=push_time_to, push_state=push_state, stop_time_from=stop_time_from, stop_time_to=stop_time_to, package_state=package_state, tracking_state=tracking_state, page_no=page_no)

    async def delete(self, body: list[DeleteTrackItemV1]) -> BatchResponseV1:
        return await asyncio.to_thread(self._sync.delete, body)

    async def change_carrier(self, body: list[ChangeCarrierItemV1]) -> BatchResponseV1:
        return await asyncio.to_thread(self._sync.change_carrier, body)

    async def change_info(self, *, number: str, carrier: Optional[int] = None, items: ChangeInfoItemV1Items) -> BatchResponseV1:
        return await asyncio.to_thread(self._sync.change_info, number=number, carrier=carrier, items=items)

    async def get_info(self, body: list[TrackNumberRefV1]) -> TrackInfoResponseV1:
        return await asyncio.to_thread(self._sync.get_info, body)

    async def push(self, body: list[TrackNumberRefV1]) -> BatchResponseV1:
        return await asyncio.to_thread(self._sync.push, body)

    async def register(self, body: list[RegisterItemV1]) -> RegisterResponseV1:
        return await asyncio.to_thread(self._sync.register, body)

    async def retrack(self, body: list[TrackNumberRefV1]) -> BatchResponseV1:
        return await asyncio.to_thread(self._sync.retrack, body)

    async def stop(self, body: list[TrackNumberRefV1]) -> BatchResponseV1:
        return await asyncio.to_thread(self._sync.stop, body)
