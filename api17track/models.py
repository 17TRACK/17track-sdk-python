from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


@dataclass
class RegisterItem:
    number: str
    lang: Optional[str] = None
    translation_mode: Optional[RegisterItemTranslationMode] = None
    email: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    auto_detection: Optional[bool] = None
    origin_country: Optional[str] = None
    ship_date: Optional[str] = None
    destination_postal_code: Optional[str] = None
    destination_country: Optional[str] = None
    destination_city: Optional[str] = None
    shipper: Optional[str] = None
    consignee: Optional[str] = None
    phone_number_last_4: Optional[str] = None
    phone_number: Optional[str] = None
    cpf_or_cnpj: Optional[str] = None
    special_tracking_info: Optional[SpecialTrackingInfo] = None
    tag: Optional[str] = None
    remark: Optional[str] = None


class RegisterItemTranslationMode(str, Enum):
    DENIED = "Denied"
    USE_DEFAULT_LANG = "UseDefaultLang"
    USE_THIRD_PARTY_SERVICES = "UseThirdPartyServices"


@dataclass
class SpecialTrackingInfo:
    number_type: Optional[str] = None
    parameter: Optional[str] = None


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
    lang: Optional[str] = None
    origin_country: Optional[str] = None
    ship_date: Optional[str] = None
    destination_postal_code: Optional[str] = None
    destination_country: Optional[str] = None
    destination_city: Optional[str] = None
    shipper: Optional[str] = None
    consignee: Optional[str] = None
    phone_number_last_4: Optional[str] = None
    phone_number: Optional[str] = None
    cpf_or_cnpj: Optional[str] = None
    special_tracking_info: Optional[SpecialTrackingInfo] = None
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
    provider_lang: Optional[str] = None
    provider_tips: Optional[str] = None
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
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    origin_country: Optional[str] = None
    ship_date: Optional[str] = None
    destination_postal_code: Optional[str] = None
    destination_country: Optional[str] = None
    destination_city: Optional[str] = None
    shipper: Optional[str] = None
    consignee: Optional[str] = None
    phone_number_last_4: Optional[str] = None
    phone_number: Optional[str] = None
    cpf_or_cnpj: Optional[str] = None
    special_tracking_info: Optional[SpecialTrackingInfo] = None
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
    sync_status: Optional[bool] = None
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
    origin_country: Optional[str] = None
    ship_date: Optional[str] = None
    destination_postal_code: Optional[str] = None
    destination_country: Optional[str] = None
    destination_city: Optional[str] = None
    shipper: Optional[str] = None
    consignee: Optional[str] = None
    phone_number_last_4: Optional[str] = None
    phone_number: Optional[str] = None
    cpf_or_cnpj: Optional[str] = None
    special_tracking_info: Optional[SpecialTrackingInfo] = None
    data_origin: Optional[TrackListQueryDataOrigin] = None
    carrier: Optional[int] = None
    final_carrier: Optional[int] = None
    package_status: Optional[LatestStatusStatus] = None
    shipping_country: Optional[str] = None
    recipient_country: Optional[str] = None
    register_time: Optional[str] = None
    tracking_status: Optional[TrackListQueryTrackingStatus] = None
    sync_status: Optional[bool] = None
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
    items: ChangeInfoFields
    carrier: Optional[int] = None


@dataclass
class ChangeInfoFields:
    tag: Optional[str] = None
    origin_country: Optional[str] = None
    ship_date: Optional[str] = None
    destination_postal_code: Optional[str] = None
    destination_country: Optional[str] = None
    destination_city: Optional[str] = None
    shipper: Optional[str] = None
    consignee: Optional[str] = None
    phone_number_last_4: Optional[str] = None
    phone_number: Optional[str] = None
    cpf_or_cnpj: Optional[str] = None
    special_tracking_info: Optional[SpecialTrackingInfo] = None
    lang: Optional[str] = None
    translation_mode: Optional[RegisterItemTranslationMode] = None
    remark: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None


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


@dataclass
class AwbRegisterItem:
    number: str
    tag: Optional[str] = None


@dataclass
class AwbBatchResponse:
    code: int
    data: AwbBatchResponseData


@dataclass
class AwbBatchResponseData:
    accepted: Optional[list[AwbAcceptedItem]] = None
    rejected: Optional[list[AwbRejectedItem]] = None


@dataclass
class AwbAcceptedItem:
    number: Optional[str] = None
    tag: Optional[str] = None


@dataclass
class AwbRejectedItem:
    number: Optional[str] = None
    error: Optional[AwbErrorDetail] = None


@dataclass
class AwbErrorDetail:
    code: Optional[int] = None
    message: Optional[str] = None


@dataclass
class AwbTrackListQuery:
    number: Optional[str] = None
    icao: Optional[str] = None
    register_time_from: Optional[str] = None
    register_time_to: Optional[str] = None
    track_time_from: Optional[str] = None
    track_time_to: Optional[str] = None
    tracking_status: Optional[TrackListQueryTrackingStatus] = None
    push_time_from: Optional[str] = None
    push_time_to: Optional[str] = None
    push_status: Optional[TrackListQueryPushStatus] = None
    stop_track_time_from: Optional[str] = None
    stop_track_time_to: Optional[str] = None
    package_status: Optional[AwbTrackListQueryPackageStatus] = None
    order_by: Optional[TrackListQueryOrderBy] = None
    page_no: Optional[int] = None


class AwbTrackListQueryPackageStatus(str, Enum):
    NOT_FOUND = "NotFound"
    BOOKED = "Booked"
    RECEIVED = "Received"
    IN_TRANSIT = "InTransit"
    ARRIVED = "Arrived"
    NOTIFIED = "Notified"
    DELIVERED = "Delivered"


@dataclass
class AwbTrackListResponse:
    code: int
    data: AwbTrackListResponseData
    page: Optional[AwbTrackListResponsePage] = None


@dataclass
class AwbTrackListResponsePage:
    data_total: Optional[int] = None
    page_total: Optional[int] = None
    page_no: Optional[int] = None
    page_size: Optional[int] = None


@dataclass
class AwbTrackListResponseData:
    accepted: Optional[list[AwbTrackListItem]] = None


@dataclass
class AwbTrackListItem:
    number: Optional[str] = None
    icao: Optional[str] = None
    origin: Optional[str] = None
    origin_iata: Optional[str] = None
    destination: Optional[str] = None
    destination_iata: Optional[str] = None
    pieces: Optional[str] = None
    weight: Optional[str] = None
    volume: Optional[str] = None
    is_house_awb: Optional[str] = None
    register_time: Optional[str] = None
    tracking_status: Optional[TrackListQueryTrackingStatus] = None
    package_status: Optional[AwbTrackListQueryPackageStatus] = None
    track_time: Optional[str] = None
    push_time: Optional[str] = None
    push_status: Optional[str] = None
    push_status_code: Optional[int] = None
    stop_track_time: Optional[str] = None
    stop_track_reason: Optional[TrackListItemStopTrackReason] = None
    is_retracked: Optional[bool] = None
    tag: Optional[str] = None


@dataclass
class AwbNumberRef:
    number: str


@dataclass
class AwbTrackInfoResponse:
    code: int
    data: AwbTrackInfoResponseData


@dataclass
class AwbTrackInfoResponseData:
    accepted: Optional[list[AwbTrackInfoDetail]] = None
    rejected: Optional[list[AwbRejectedItem]] = None


@dataclass
class AwbTrackInfoDetail:
    number: Optional[str] = None
    carrier: Optional[int] = None
    icao: Optional[str] = None
    tag: Optional[str] = None
    track_info: Optional[AwbTrackInfoDetailTrackInfo] = None


@dataclass
class AwbTrackInfoDetailTrackInfo:
    active: Optional[AwbTrackInfoDetailTrackInfoActive] = None
    shipment: Optional[AwbTrackInfoDetailTrackInfoShipment] = None


@dataclass
class AwbTrackInfoDetailTrackInfoActive:
    latest_flight: Optional[AwbTrackInfoDetailTrackInfoActiveLatestFlight] = None
    is_house_awb: Optional[bool] = None
    flight_routes: Optional[AwbTrackInfoDetailTrackInfoActiveFlightRoutes] = None


@dataclass
class AwbTrackInfoDetailTrackInfoActiveLatestFlight:
    flight_no: Optional[str] = None
    departure: Optional[AwbFlightTimestamp] = None
    arrived: Optional[AwbFlightTimestamp] = None


@dataclass
class AwbFlightTimestamp:
    date_type: Optional[AwbFlightTimestampDateType] = None
    date: Optional[str] = None


class AwbFlightTimestampDateType(str, Enum):
    STD = "STD"
    STA = "STA"
    ETD = "ETD"
    ETA = "ETA"
    ATD = "ATD"
    ATA = "ATA"
    UTD = "UTD"
    UTA = "UTA"


@dataclass
class AwbTrackInfoDetailTrackInfoActiveFlightRoutes:
    airport_routes: Optional[list[str]] = None


@dataclass
class AwbTrackInfoDetailTrackInfoShipment:
    latest_hash: Optional[int] = None
    latest_sync_status: Optional[str] = None
    latest_sync_time: Optional[str] = None
    latest_status: Optional[AwbTrackInfoDetailTrackInfoShipmentLatestStatus] = None
    awb_info: Optional[AwbBasicInfo] = None
    awb_transport_infos: Optional[list[AwbTransportLeg]] = None
    awb_tracking_infos: Optional[list[AwbTrackingEvent]] = None


@dataclass
class AwbTrackInfoDetailTrackInfoShipmentLatestStatus:
    status: Optional[AwbTrackListQueryPackageStatus] = None


@dataclass
class AwbBasicInfo:
    name: Optional[str] = None
    pieces: Optional[int] = None
    weight: Optional[str] = None
    weight_unit: Optional[str] = None
    volume: Optional[str] = None
    volume_unit: Optional[str] = None
    origin_iata: Optional[str] = None
    origin: Optional[str] = None
    destination_iata: Optional[str] = None
    destination: Optional[str] = None
    shipper: Optional[str] = None
    shipper_phone: Optional[str] = None
    consignee: Optional[str] = None
    consignee_phone: Optional[str] = None
    status: Optional[str] = None


@dataclass
class AwbTransportLeg:
    flight_no: Optional[str] = None
    std: Optional[str] = None
    sta: Optional[str] = None
    etd: Optional[str] = None
    eta: Optional[str] = None
    atd: Optional[str] = None
    ata: Optional[str] = None
    utd: Optional[str] = None
    uta: Optional[str] = None
    origin_iata: Optional[str] = None
    origin: Optional[str] = None
    destination_iata: Optional[str] = None
    destination: Optional[str] = None
    pieces: Optional[int] = None
    weight: Optional[str] = None
    weight_unit: Optional[str] = None
    volume: Optional[str] = None
    volume_unit: Optional[str] = None
    status: Optional[str] = None


@dataclass
class AwbTrackingEvent:
    flight_no: Optional[str] = None
    status_code: Optional[str] = None
    description: Optional[str] = None
    date: Optional[str] = None
    planned: Optional[bool] = None
    station: Optional[str] = None
    pieces: Optional[int] = None
    weight: Optional[str] = None
    weight_unit: Optional[str] = None
    volume: Optional[str] = None
    volume_unit: Optional[str] = None
