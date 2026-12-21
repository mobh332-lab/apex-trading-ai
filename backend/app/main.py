from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import SQLAlchemyError

from backend.app.core.cache import check_redis
from backend.app.core.database import check_database

from backend.app.api.market_data import router as market_data_router

app = FastAPI(
    title="APEX TRADING AI API",
    version="0.2.0",
    description="Research and analytics API. No brokerage order execution is provided.",
)

app.include_router(market_data_router)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    """Return a lightweight process health status."""
    return {"status": "ok", "service": "apex-trading-ai-api"}


@app.get("/", tags=["system"])
async def root() -> dict[str, str]:
    return {"name": "APEX TRADING AI API", "docs": "/docs"}


@app.get("/health/dependencies", tags=["system"])
async def dependency_health() -> dict[str, object]:
    """Check database and cache connectivity without exposing credentials."""
    try:
        database_ok = await check_database()
    except SQLAlchemyError:
        database_ok = False
    try:
        redis_ok = await check_redis()
    except Exception:
        redis_ok = False

    result = {
        "status": "ok" if database_ok and redis_ok else "degraded",
        "postgres": "ok" if database_ok else "unavailable",
        "redis": "ok" if redis_ok else "unavailable",
    }
    if not database_ok or not redis_ok:
        raise HTTPException(status_code=503, detail=result)
    return result
