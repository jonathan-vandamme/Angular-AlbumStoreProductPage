# TrainIQ Monorepo Bootstrap

This is a clean monorepo scaffold for **TrainIQ**: a private, AI-powered endurance training assistant.

## Structure

- `apps/api` — FastAPI service for webhooks, chat endpoints, and health checks.
- `apps/agent` — Agent runtime service (tool orchestration entrypoint).
- `packages/analytics` — Python analytics primitives (metrics, models, feature engineering).
- `packages/common` — Shared schemas and utilities.
- `infra/` — Local infrastructure bootstrap (Postgres/Redis + initialization scripts).
- `scripts/` — Helper scripts for local development.

## Quick start

```bash
cd trainiq
cp .env.example .env
docker compose up --build
```

Services:
- API: http://localhost:8000/health
- Agent: http://localhost:8001/health

## Next implementation steps

1. Add Strava/Garmin ingestion routes in `apps/api`.
2. Add canonical schema migrations.
3. Add analytics jobs in `packages/analytics`.
4. Add chat adapters (WhatsApp/Telegram/SMS).
