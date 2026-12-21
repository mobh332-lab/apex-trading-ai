from fastapi import FastAPI

app = FastAPI(
    title="APEX TRADING AI API",
    version="0.1.0",
    description="Research and analytics API. No brokerage order execution is provided.",
)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    """Return a lightweight process health status."""
    return {"status": "ok", "service": "apex-trading-ai-api"}


@app.get("/", tags=["system"])
async def root() -> dict[str, str]:
    return {"name": "APEX TRADING AI API", "docs": "/docs"}
