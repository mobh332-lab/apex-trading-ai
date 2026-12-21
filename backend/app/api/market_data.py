import re
from collections.abc import Awaitable, Callable
from datetime import UTC, datetime
from typing import Any

from fastapi import APIRouter, HTTPException

from backend.app.providers.massive import (
    MassiveAPIError,
    MassiveClient,
    MassiveConfigurationError,
)

router = APIRouter(prefix="/api/v1/market", tags=["market-data"])
_SYMBOL = re.compile(r"^[A-Z0-9.:_-]{1,24}$")


def _validate_symbol(value: str) -> str:
    symbol = value.strip().upper()
    if not _SYMBOL.fullmatch(symbol):
        raise HTTPException(status_code=422, detail="Invalid market symbol")
    return symbol


async def _fetch(call: Callable[[], Awaitable[dict[str, Any]]]) -> dict[str, Any]:
    try:
        data = await call()
    except MassiveConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except MassiveAPIError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return {
        "source": "Massive",
        "retrieved_at": datetime.now(UTC).isoformat(),
        "data": data,
    }


@router.get("/stocks/{ticker}/snapshot")
async def stock_snapshot(ticker: str) -> dict[str, Any]:
    symbol = _validate_symbol(ticker)
    return await _fetch(lambda: MassiveClient().stock_snapshot(symbol))


@router.get("/options/{underlying}/chain")
async def options_chain(underlying: str) -> dict[str, Any]:
    symbol = _validate_symbol(underlying)
    return await _fetch(lambda: MassiveClient().options_chain_snapshot(symbol))
