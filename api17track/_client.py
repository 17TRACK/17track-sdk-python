from __future__ import annotations

import os
from typing import Any, Optional

from ._transport import Transport
from .resources import AirCargoResource, QuotaResource, TrackingResource, AsyncAirCargoResource, AsyncQuotaResource, AsyncTrackingResource


class Client:
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> None:
        key = api_key if api_key is not None else os.environ.get("17TRACK_API_KEY")
        self._transport = Transport(base_url=base_url, api_key=key, timeout=timeout, max_retries=max_retries)
        self.air_cargo = AirCargoResource(self._transport)
        self.quota = QuotaResource(self._transport)
        self.tracking = TrackingResource(self._transport)

    def close(self) -> None:
        return None

    def __enter__(self) -> Client:
        return self

    def __exit__(self, *_args: Any) -> None:
        self.close()


class AsyncClient:
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> None:
        key = api_key if api_key is not None else os.environ.get("17TRACK_API_KEY")
        self._transport = Transport(base_url=base_url, api_key=key, timeout=timeout, max_retries=max_retries)
        self.air_cargo = AsyncAirCargoResource(self._transport)
        self.quota = AsyncQuotaResource(self._transport)
        self.tracking = AsyncTrackingResource(self._transport)

    async def close(self) -> None:
        return None

    async def __aenter__(self) -> AsyncClient:
        return self

    async def __aexit__(self, *_args: Any) -> None:
        await self.close()
