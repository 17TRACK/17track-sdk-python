from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


@dataclass
class RegisterItemV1:
    number: str
    extra_param: Optional[str] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    auto_detection: Optional[bool] = None
    tag: Optional[str] = None


@dataclass
class RegisterResponseV1:
    code: Optional[int] = None
    data: Optional[RegisterResponseV1Data] = None


@dataclass
class RegisterResponseV1Data:
    accepted: Optional[list[RegisterResponseV1DataAcceptedItem]] = None
    rejected: Optional[list[RegisterResponseV1DataRejectedItem]] = None


@dataclass
class RegisterResponseV1DataAcceptedItem:
    origin: Optional[int] = None
    number: Optional[str] = None
    carrier: Optional[int] = None


@dataclass
class RegisterResponseV1DataRejectedItem:
    number: Optional[str] = None
    carrier: Optional[int] = None
    error: Optional[ErrorDetailV1] = None


@dataclass
class ErrorDetailV1:
    code: Optional[int] = None
    message: Optional[str] = None


@dataclass
class TrackNumberRefV1:
    number: str
    carrier: Optional[int] = None


@dataclass
class TrackInfoResponseV1:
    code: Optional[int] = None
    data: Optional[TrackInfoResponseV1Data] = None


@dataclass
class TrackInfoResponseV1Data:
    accepted: Optional[list[TrackInfoResponseV1DataAcceptedItem]] = None
    rejected: Optional[list[RegisterResponseV1DataRejectedItem]] = None


@dataclass
class TrackInfoResponseV1DataAcceptedItem:
    number: Optional[str] = None
    tag: Optional[str] = None
    track: Optional[TrackInfoResponseV1DataAcceptedItemTrack] = None


@dataclass
class TrackInfoResponseV1DataAcceptedItemTrack:
    w1: Optional[int] = None
    w2: Optional[int] = None
    b: Optional[int] = None
    c: Optional[int] = None
    z0: Optional[EventV1] = None
    z1: Optional[list[EventV1]] = None
    z2: Optional[list[EventV1]] = None
    z9: Optional[list[EventV1]] = None
    ygt1: Optional[int] = None
    ygt2: Optional[int] = None
    ygt9: Optional[int] = None
    ylt1: Optional[str] = None
    ylt2: Optional[str] = None
    ylt9: Optional[str] = None
    is1: Optional[int] = None
    is2: Optional[int] = None
    ln1: Optional[str] = None
    ln2: Optional[str] = None
    ln9: Optional[str] = None
    hs: Optional[int] = None
    e: Optional[TrackInfoResponseV1DataAcceptedItemTrackE] = None
    f: Optional[int] = None
    yt: Optional[str] = None
    zex: Optional[TrackInfoResponseV1DataAcceptedItemTrackZex] = None


@dataclass
class EventV1:
    a: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    d: Optional[str] = None
    z: Optional[str] = None


class TrackInfoResponseV1DataAcceptedItemTrackE(int, Enum):
    _0 = 0
    _10 = 10
    _20 = 20
    _30 = 30
    _35 = 35
    _40 = 40
    _50 = 50


@dataclass
class TrackInfoResponseV1DataAcceptedItemTrackZex:
    tr_c: Optional[int] = field(default=None, metadata={"wire": "trC"})
    tr_n: Optional[str] = field(default=None, metadata={"wire": "trN"})


@dataclass
class TrackListQueryV1:
    number: Optional[str] = None
    carrier: Optional[int] = None
    register_time_from: Optional[str] = None
    register_time_to: Optional[str] = None
    tracking_time_from: Optional[str] = None
    tracking_time_to: Optional[str] = None
    push_time_from: Optional[str] = None
    push_time_to: Optional[str] = None
    push_state: Optional[TrackListQueryV1PushState] = None
    stop_time_from: Optional[str] = None
    stop_time_to: Optional[str] = None
    package_state: Optional[TrackInfoResponseV1DataAcceptedItemTrackE] = None
    tracking_state: Optional[TrackListQueryV1TrackingState] = None
    page_no: Optional[int] = None


class TrackListQueryV1PushState(int, Enum):
    _0 = 0
    _1 = 1
    _2 = 2


class TrackListQueryV1TrackingState(int, Enum):
    _0 = 0
    _1 = 1


@dataclass
class TrackListResponseV1:
    code: Optional[int] = None
    data: Optional[TrackListResponseV1Data] = None


@dataclass
class TrackListResponseV1Data:
    accepted: Optional[list[TrackListResponseV1DataAcceptedItem]] = None
    errors: Optional[list[ErrorDetailV1]] = None


@dataclass
class TrackListResponseV1DataAcceptedItem:
    number: Optional[str] = None
    w1: Optional[int] = None
    w2: Optional[int] = None
    b: Optional[int] = None
    c: Optional[int] = None
    e: Optional[int] = None
    rt: Optional[str] = None
    tt: Optional[str] = None
    pt: Optional[str] = None
    ps: Optional[int] = None
    st: Optional[str] = None
    sr: Optional[int] = None
    ir: Optional[bool] = None
    ts: Optional[bool] = None
    mc: Optional[int] = None
    tag: Optional[str] = None


@dataclass
class BatchResponseV1:
    code: Optional[int] = None
    data: Optional[BatchResponseV1Data] = None


@dataclass
class BatchResponseV1Data:
    accepted: Optional[list[TrackNumberRefV1]] = None
    rejected: Optional[list[RegisterResponseV1DataRejectedItem]] = None


@dataclass
class ChangeCarrierItemV1:
    number: str
    carrier_new: int
    carrier_old: Optional[int] = None
    final_carrier_old: Optional[int] = None
    final_carrier_new: Optional[int] = None


@dataclass
class ChangeInfoItemV1:
    number: str
    items: ChangeInfoItemV1Items
    carrier: Optional[int] = None


@dataclass
class ChangeInfoItemV1Items:
    tag: Optional[str] = None
    param: Optional[str] = None


@dataclass
class DeleteTrackItemV1:
    number: str
    carrier: int
