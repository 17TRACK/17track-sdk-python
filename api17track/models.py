from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


@dataclass
class RegisterItem:
    number: str
    lang: Optional[str] = None
    email: Optional[str] = None
    param: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    auto_detection: Optional[bool] = None
    tag: Optional[str] = None
    remark: Optional[str] = None


@dataclass
class RegisterResponse:
    code: int
    data: RegisterResponseData


@dataclass
class RegisterResponseData:
    accepted: Optional[list[AcceptedItem]] = None
    rejected: Optional[list[RejectedItem]] = None


@dataclass
class AcceptedItem:
    origin: Optional[int] = None
    number: Optional[str] = None
    carrier: Optional[int] = None
    tag: Optional[str] = None
    email: Optional[str] = None
    lang: Optional[str] = None


@dataclass
class RejectedItem:
    number: Optional[str] = None
    carrier: Optional[int] = None
    error: Optional[ErrorDetail] = None


@dataclass
class ErrorDetail:
    code: int
    message: str


@dataclass
class TrackNumberRef:
    number: str
    carrier: Optional[int] = None


@dataclass
class TrackInfoResponse:
    code: int
    data: TrackInfoResponseData


@dataclass
class TrackInfoResponseData:
    accepted: Optional[list[TrackInfoDetail]] = None
    rejected: Optional[list[RejectedItem]] = None


@dataclass
class TrackInfoDetail:
    number: Optional[str] = None
    carrier: Optional[int] = None
    param: Optional[str] = None
    tag: Optional[str] = None
    track_info: Optional[TrackInfoDetailTrackInfo] = None


@dataclass
class TrackInfoDetailTrackInfo:
    shipping_info: Optional[ShippingInfo] = None
    latest_status: Optional[LatestStatus] = None
    latest_event: Optional[TrackEvent] = None
    time_metrics: Optional[TimeMetrics] = None
    milestone: Optional[list[MilestoneItem]] = None
    misc_info: Optional[MiscInfo] = None
    tracking: Optional[TrackInfoDetailTrackInfoTracking] = None


@dataclass
class ShippingInfo:
    shipper_address: Optional[AddressInfo] = None
    recipient_address: Optional[AddressInfo] = None


@dataclass
class AddressInfo:
    country: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    street: Optional[str] = None
    postal_code: Optional[str] = None
    coordinates: Optional[GeoCoordinates] = None


@dataclass
class GeoCoordinates:
    longitude: Optional[str] = None
    latitude: Optional[str] = None


@dataclass
class LatestStatus:
    status: Optional[LatestStatusStatus] = None
    sub_status: Optional[LatestStatusSubStatus] = None
    sub_status_descr: Optional[str] = None


class LatestStatusStatus(str, Enum):
    NOT_FOUND = "NotFound"
    INFO_RECEIVED = "InfoReceived"
    IN_TRANSIT = "InTransit"
    EXPIRED = "Expired"
    AVAILABLE_FOR_PICKUP = "AvailableForPickup"
    OUT_FOR_DELIVERY = "OutForDelivery"
    DELIVERY_FAILURE = "DeliveryFailure"
    DELIVERED = "Delivered"
    EXCEPTION = "Exception"


class LatestStatusSubStatus(str, Enum):
    NOT_FOUND_OTHER = "NotFound_Other"
    NOT_FOUND_INVALID_CODE = "NotFound_InvalidCode"
    INFO_RECEIVED = "InfoReceived"
    IN_TRANSIT_PICKED_UP = "InTransit_PickedUp"
    IN_TRANSIT_OTHER = "InTransit_Other"
    IN_TRANSIT_DEPARTURE = "InTransit_Departure"
    IN_TRANSIT_ARRIVAL = "InTransit_Arrival"
    IN_TRANSIT_CUSTOMS_PROCESSING = "InTransit_CustomsProcessing"
    IN_TRANSIT_CUSTOMS_RELEASED = "InTransit_CustomsReleased"
    IN_TRANSIT_CUSTOMS_REQUIRING_INFORMATION = "InTransit_CustomsRequiringInformation"
    EXPIRED_OTHER = "Expired_Other"
    AVAILABLE_FOR_PICKUP_OTHER = "AvailableForPickup_Other"
    OUT_FOR_DELIVERY_OTHER = "OutForDelivery_Other"
    DELIVERY_FAILURE_OTHER = "DeliveryFailure_Other"
    DELIVERY_FAILURE_NO_BODY = "DeliveryFailure_NoBody"
    DELIVERY_FAILURE_SECURITY = "DeliveryFailure_Security"
    DELIVERY_FAILURE_REJECTED = "DeliveryFailure_Rejected"
    DELIVERY_FAILURE_INVALID_ADDRESS = "DeliveryFailure_InvalidAddress"
    DELIVERED_OTHER = "Delivered_Other"
    EXCEPTION_OTHER = "Exception_Other"
    EXCEPTION_RETURNING = "Exception_Returning"
    EXCEPTION_RETURNED = "Exception_Returned"
    EXCEPTION_NO_BODY = "Exception_NoBody"
    EXCEPTION_SECURITY = "Exception_Security"
    EXCEPTION_DAMAGE = "Exception_Damage"
    EXCEPTION_REJECTED = "Exception_Rejected"
    EXCEPTION_DELAYED = "Exception_Delayed"
    EXCEPTION_LOST = "Exception_Lost"
    EXCEPTION_DESTROYED = "Exception_Destroyed"
    EXCEPTION_CANCEL = "Exception_Cancel"


@dataclass
class TrackEvent:
    time_iso: Optional[str] = None
    time_utc: Optional[str] = None
    time_raw: Optional[TimeRaw] = None
    description: Optional[str] = None
    description_translation: Optional[DescriptionTranslation] = None
    location: Optional[str] = None
    stage: Optional[str] = None
    sub_status: Optional[str] = None
    address: Optional[AddressInfo] = None


@dataclass
class TimeRaw:
    date: Optional[str] = None
    time: Optional[str] = None
    timezone: Optional[str] = None


@dataclass
class DescriptionTranslation:
    lang: Optional[str] = None
    description: Optional[str] = None


@dataclass
class TimeMetrics:
    days_after_order: Optional[int] = None
    days_of_transit: Optional[int] = None
    days_of_transit_done: Optional[int] = None
    days_after_last_update: Optional[int] = None
    estimated_delivery_date: Optional[EstimatedDeliveryDate] = None


@dataclass
class EstimatedDeliveryDate:
    source: Optional[str] = None
    from_: Optional[str] = field(default=None, metadata={"wire": "from"})
    to: Optional[str] = None


@dataclass
class MilestoneItem:
    key_stage: Optional[MilestoneItemKeyStage] = None
    time_iso: Optional[str] = None
    time_utc: Optional[str] = None
    time_raw: Optional[TimeRaw] = None


class MilestoneItemKeyStage(str, Enum):
    INFO_RECEIVED = "InfoReceived"
    PICKED_UP = "PickedUp"
    DEPARTURE = "Departure"
    ARRIVAL = "Arrival"
    AVAILABLE_FOR_PICKUP = "AvailableForPickup"
    OUT_FOR_DELIVERY = "OutForDelivery"
    DELIVERED = "Delivered"
    RETURNING = "Returning"
    RETURNED = "Returned"


@dataclass
class MiscInfo:
    risk_factor: Optional[int] = None
    service_type: Optional[str] = None
    weight_raw: Optional[str] = None
    weight_kg: Optional[str] = None
    pieces: Optional[str] = None
    dimensions: Optional[str] = None
    customer_number: Optional[str] = None
    reference_number: Optional[str] = None
    local_number: Optional[str] = None
    local_provider: Optional[str] = None
    local_key: Optional[int] = None


@dataclass
class TrackInfoDetailTrackInfoTracking:
    providers_hash: Optional[int] = None
    providers: Optional[list[ProviderTracking]] = None


@dataclass
class ProviderTracking:
    provider: Optional[ProviderMeta] = None
    service_type: Optional[str] = None
    latest_sync_status: Optional[ProviderTrackingLatestSyncStatus] = None
    latest_sync_time: Optional[str] = None
    events_hash: Optional[int] = None
    events: Optional[list[TrackEvent]] = None


@dataclass
class ProviderMeta:
    key: Optional[int] = None
    name: Optional[str] = None
    alias: Optional[str] = None
    tel: Optional[str] = None
    homepage: Optional[str] = None
    country: Optional[str] = None


class ProviderTrackingLatestSyncStatus(str, Enum):
    SUCCESS = "Success"
    FAILURE = "Failure"


@dataclass
class RealTimeTrackItem:
    number: str
    param: Optional[str] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    cache_level: Optional[int] = field(default=None, metadata={"wire": "cacheLevel"})


@dataclass
class TrackListQuery:
    number: Optional[str] = None
    carrier: Optional[int] = None
    data_origin: Optional[TrackListQueryDataOrigin] = None
    package_status: Optional[LatestStatusStatus] = None
    register_time_from: Optional[str] = None
    register_time_to: Optional[str] = None
    tracking_status: Optional[TrackListQueryTrackingStatus] = None
    track_time_from: Optional[str] = None
    track_time_to: Optional[str] = None
    push_time_from: Optional[str] = None
    push_time_to: Optional[str] = None
    push_status: Optional[TrackListQueryPushStatus] = None
    push_status_code: Optional[int] = None
    stop_track_time_from: Optional[str] = None
    stop_track_time_to: Optional[str] = None
    page_no: Optional[int] = None
    order_by: Optional[TrackListQueryOrderBy] = None


class TrackListQueryDataOrigin(str, Enum):
    API = "Api"
    MANUAL = "Manual"
    IMPORT = "Import"


class TrackListQueryTrackingStatus(str, Enum):
    TRACKING = "Tracking"
    STOPPED = "Stopped"


class TrackListQueryPushStatus(str, Enum):
    NOT_PUSHED = "NotPushed"
    SUCCESS = "Success"
    FAILURE = "Failure"


class TrackListQueryOrderBy(str, Enum):
    REGISTER_TIME_ASC = "RegisterTimeAsc"
    REGISTER_TIME_DESC = "RegisterTimeDesc"
    PUSH_TIME_ASC = "PushTimeAsc"
    PUSH_TIME_DESC = "PushTimeDesc"
    TRACK_TIME_ASC = "TrackTimeAsc"
    TRACK_TIME_DESC = "TrackTimeDesc"


@dataclass
class TrackListResponse:
    code: int
    data: TrackListResponseData
    page: Optional[TrackListResponsePage] = None


@dataclass
class TrackListResponsePage:
    data_total: Optional[int] = None
    page_total: Optional[int] = None
    page_no: Optional[int] = None
    page_size: Optional[int] = None


@dataclass
class TrackListResponseData:
    accepted: Optional[list[TrackListItem]] = None


@dataclass
class TrackListItem:
    number: Optional[str] = None
    param: Optional[str] = None
    param_type: Optional[TrackListItemParamType] = None
    data_origin: Optional[TrackListQueryDataOrigin] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    package_status: Optional[LatestStatusStatus] = None
    shipping_country: Optional[str] = None
    recipient_country: Optional[str] = None
    register_time: Optional[str] = None
    tracking_status: Optional[TrackListQueryTrackingStatus] = None
    track_time: Optional[str] = None
    push_time: Optional[str] = None
    push_status: Optional[TrackListQueryPushStatus] = None
    push_status_code: Optional[int] = None
    stop_track_time: Optional[str] = None
    stop_track_reason: Optional[TrackListItemStopTrackReason] = None
    is_retracked: Optional[bool] = None
    carrier_change_count: Optional[int] = None
    tag: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    email: Optional[str] = None
    lang: Optional[str] = None
    remark: Optional[str] = None
    latest_event_time: Optional[str] = None
    latest_event_info: Optional[str] = None
    days_after_order: Optional[int] = None
    days_after_last_update: Optional[int] = None
    days_of_transit: Optional[int] = None
    days_of_transit_done: Optional[int] = None
    delievery_time: Optional[str] = None
    pickup_time: Optional[str] = None


class TrackListItemParamType(str, Enum):
    NONE = "None"
    POSTAL_CODE = "PostalCode"
    PHONE_LAST4_DIGITS = "PhoneLast4Digits"
    COUNTRY_POSTAL_CODE = "CountryPostalCode"
    ORIGIN_OFFICE = "OriginOffice"
    CLIENT = "Client"


class TrackListItemStopTrackReason(str, Enum):
    EXPIRED = "Expired"
    BY_REQUEST = "ByRequest"
    INVALID_CARRIER = "InvalidCarrier"


@dataclass
class BatchOperationResponse:
    code: int
    data: BatchOperationResponseData


@dataclass
class BatchOperationResponseData:
    accepted: Optional[list[TrackNumberRef]] = None
    rejected: Optional[list[RejectedItem]] = None


@dataclass
class ChangeCarrierItem:
    number: str
    carrier_new: int
    carrier_old: Optional[int] = None
    final_carrier_old: Optional[int] = None
    final_carrier_new: Optional[int] = None


@dataclass
class ChangeCarrierResponse:
    code: int
    data: ChangeCarrierResponseData


@dataclass
class ChangeCarrierResponseData:
    accepted: Optional[list[ChangeCarrierAcceptedItem]] = None
    rejected: Optional[list[RejectedItem]] = None


@dataclass
class ChangeCarrierAcceptedItem:
    number: Optional[str] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None


@dataclass
class ChangeInfoItem:
    number: str
    items: ChangeInfoItemItems
    carrier: Optional[int] = None


@dataclass
class ChangeInfoItemItems:
    tag: Optional[str] = None
    param: Optional[str] = None
    lang: Optional[str] = None


@dataclass
class QuotaResponse:
    code: int
    data: QuotaResponseData


@dataclass
class QuotaResponseData:
    quota_total: Optional[int] = None
    quota_used: Optional[int] = None
    quota_remain: Optional[int] = None
    today_used: Optional[int] = None
    max_track_daily: Optional[int] = None
    free_email_quota: Optional[int] = None
    free_email_quotaused: Optional[int] = None
