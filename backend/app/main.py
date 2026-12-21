from fastapi import FastAPI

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
