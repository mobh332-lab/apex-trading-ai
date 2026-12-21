from typing import Any

import httpx

from backend.app.core.config import get_settings


class MassiveConfigurationError(RuntimeError):
    pass


class MassiveAPIError(RuntimeError):
    pass


class MassiveClient:
    """Small async REST client; API keys are sent only in the Authorization header."""

    def __init__(self) -> None:
        settings = get_settings()
        if not settings.massive_api_key:
            raise MassiveConfigurationError("MASSIVE_API_KEY is not configured")
        self._base_url = settings.massive_base_url.rstrip("/")
        self._api_key = settings.massive_api_key
        self._timeout = settings.massive_timeout_seconds

    async def _get(self, path: str) -> dict[str, Any]:
        headers = {"Authorization": f"Bearer {self._api_key}"}
        async with httpx.AsyncClient(
            base_url=self._base_url,
            timeout=self._timeout,
            headers=headers,
        ) as client:
            response = await client.get(path)
        if response.is_error:
            detail = response.text[:500]
            raise MassiveAPIError(f"Massive returned HTTP {response.status_code}: {detail}")
        payload = response.json()
        if not isinstance(payload, dict):
            raise MassiveAPIError("Massive returned an unexpected response shape")
        return payload

    async def stock_snapshot(self, ticker: str) -> dict[str, Any]:
        symbol = ticker.strip().upper()
        return await self._get(
            f"/v2/snapshot/locale/us/markets/stocks/tickers/{symbol}"
        )

    async def options_chain_snapshot(self, underlying: str) -> dict[str, Any]:
        symbol = underlying.strip().upper()
        # Massive documents I:SPX for index option snapshots so Greeks are included.
        if symbol == "SPX":
            symbol = "I:SPX"
        return await self._get(f"/v3/snapshot/options/{symbol}")
