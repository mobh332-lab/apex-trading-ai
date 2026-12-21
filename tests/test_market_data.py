from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_invalid_stock_symbol_is_rejected() -> None:
    response = client.get("/api/v1/market/stocks/INVALID%20SYMBOL/snapshot")
    assert response.status_code == 422


def test_invalid_options_underlying_is_rejected() -> None:
    response = client.get("/api/v1/market/options/INVALID%20SYMBOL/chain")
    assert response.status_code == 422
