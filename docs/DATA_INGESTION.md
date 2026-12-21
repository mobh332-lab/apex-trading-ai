# Market data ingestion

## Provider

Massive REST is the initial market-data adapter. The API key is read from the local
`MASSIVE_API_KEY` environment variable and sent as an Authorization Bearer header.
Never commit `.env` or a real API key.

Official endpoint references:
- Stocks single-ticker snapshot: `GET /v2/snapshot/locale/us/markets/stocks/tickers/{stocksTicker}`
- Options chain snapshot: `GET /v3/snapshot/options/{underlyingAsset}`

For SPX options snapshots, use `I:SPX` as the underlying identifier when Greeks are required.
Entitlements are plan-dependent: fields such as last trade, last quote, Greeks and open interest
may be absent or inaccessible depending on the Stocks and Options subscriptions.

## Local services

Run `docker compose up -d postgres redis`. Configure `APEX_DATABASE_URL` and
`APEX_REDIS_URL` in the local `.env` file. Copy `.env.example` to `.env` and
set `MASSIVE_API_KEY` locally.

## API routes

- `GET /api/v1/market/stocks/{ticker}/snapshot`
- `GET /api/v1/market/options/{underlying}/chain`

Responses include the provider name and retrieval timestamp. Raw provider payloads are
preserved at this stage; normalization and persistence are the next implementation step.
A successful HTTP response does not imply every field is entitled or populated.

## Important

This adapter is read-only. It does not submit brokerage orders. No live request has been
verified until a valid API key and an entitled Massive subscription are configured locally.
