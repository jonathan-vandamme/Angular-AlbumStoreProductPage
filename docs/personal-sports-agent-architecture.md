# Building a Personal Sports AI Agent (OpenCLaw-Inspired Architecture)

This guide gives you a practical architecture you can use to build a private, self-hosted sports assistant that:

- Ingests training data from Garmin/Strava and other sources.
- Stores and versions your data locally.
- Runs analytics (VO2max trends, FTP estimates, workload, fatigue/readiness).
- Supports conversational Q&A through chat channels (WhatsApp/SMS/Telegram).
- Learns your patterns over time and gives coaching-like feedback.

## 1) Core architecture (mental model)

Think in **5 layers**:

1. **Connectors**
   - Pull data from Strava API, Garmin (or Garmin sync exports), GPX/FIT files.
   - Normalize activity payloads into a single internal schema.

2. **Data platform**
   - Raw store: immutable activity payload snapshots.
   - Curated store: cleaned tables for activities, splits, HR, power, cadence, zones.
   - Feature store: rolling metrics (CTL/ATL/TSB style, pace-power decoupling, HR drift).

3. **Analysis engine**
   - Python jobs + notebooks + scheduled pipelines.
   - Implements sport science formulas, trend detection, anomaly detection.

4. **Agent runtime**
   - Tool-using LLM with strict tool boundaries.
   - Retrieves your metrics from the database and runs Python tools on demand.
   - Uses memory (short-term chat + long-term athlete profile).

5. **Interfaces**
   - Mobile chat channel (WhatsApp via Twilio, SMS, or Telegram).
   - Optional web dashboard for charts and reports.

## 2) Recommended private deployment

A robust setup for home/private network:

- **Ingress/API**: FastAPI (Python) for webhooks + agent endpoints.
- **Task queue**: Celery/RQ + Redis for async pulls/analysis.
- **DB**: PostgreSQL + TimescaleDB extension for time-series metrics.
- **Object store**: MinIO/S3-compatible bucket for raw FIT/GPX/JSON files.
- **Orchestration**: Docker Compose first; migrate to k3s later if needed.
- **Model access**: API-based model endpoint or local model server for privacy.

## 3) Data model you should define early

Create canonical entities:

- `athlete` (id, age, sex, thresholds, zones, goals)
- `activity` (id, source, sport, start_time, duration, distance, elevation)
- `activity_stream` (time-indexed power/hr/cadence/pace/gps)
- `derived_metrics` (np, if, tss, trimp, ftp_estimate, vo2_estimate)
- `daily_readiness` (sleep, resting_hr, hrv if available)
- `training_block` (base/build/peak/taper labels)

Keep:

- **Raw payloads immutable** (for audit/recalculation).
- **Derived tables versioned** (so formula changes don’t break history).

## 4) Agent capabilities (tooling contract)

Your agent should expose tools like:

- `get_recent_activities(days=7)`
- `get_metric_trend(metric, window)`
- `estimate_ftp(method="best_20min")`
- `estimate_vo2max(method="running_vdot_proxy")`
- `detect_overreaching()`
- `generate_weekly_plan(constraints)`
- `explain_training_zones(sport)`

The LLM should never query raw DB directly; only via tools with validated inputs.

## 5) Event-driven workflow

Use this flow after each activity sync:

1. New webhook/event from Strava/Garmin sync.
2. Store raw payload and files.
3. Normalize into canonical schema.
4. Recompute daily and rolling features.
5. Run rule checks (e.g., excessive load spike > 20%).
6. Generate an insight summary.
7. Send concise message to chat channel.

This gives you proactive coaching rather than only reactive Q&A.

## 6) Sports analytics modules to add incrementally

Start simple, then grow:

### Running
- Pace zones and HR zones by terrain.
- Aerobic decoupling and efficiency factor trends.
- Fatigue signals: elevated HR at easy pace, pace suppression.

### Cycling
- FTP proxy from best efforts and power-duration curve.
- Time in zone, normalized power, intensity factor, training stress.
- Long ride fueling/bonk risk heuristics.

### Multi-sport readiness
- Acute/chronic load ratio.
- Monotony and strain metrics.
- Sleep + HRV + resting HR integration when available.

## 7) Messaging channel options

- **WhatsApp**: Twilio webhook into FastAPI.
- **SMS**: Twilio or local provider.
- **Telegram**: easiest low-cost bot channel for prototyping.

Recommended approach:
- Prototype with Telegram first.
- Move to WhatsApp once workflow quality is stable.

## 8) Security and privacy essentials

Since this is personal health/performance data:

- Run services on private network/VPN (e.g., Tailscale).
- Encrypt secrets in `.env` + vault strategy.
- Use read-only tokens where possible.
- Add per-tool authorization scopes.
- Keep an audit log of agent actions and outbound messages.

## 9) Suggested build roadmap (6 phases)

1. **Ingestion MVP**
   - Strava pull + webhook, raw payload archival.
2. **Unified schema**
   - Canonical activity/stream tables + validation.
3. **Metrics v1**
   - Weekly distance, load, zone time, trend charts.
4. **Agent v1**
   - Q&A over metrics with tool calls.
5. **Coaching v1**
   - Rule-based recommendations and alerts.
6. **Adaptive coach**
   - Personalized planning from historical response patterns.

## 10) How this maps to an OpenCLaw-style architecture

If you are studying OpenCLaw for inspiration, focus on these transferable patterns:

- **Separation of concerns** between orchestration, tools, and memory.
- **Event-first design** (ingest-trigger-analyze-notify).
- **Strong tool interfaces** with typed I/O and deterministic behavior.
- **Observability**: log every tool call and decision path.
- **Composable agents**: one “coach” agent can call specialist analyzers.

## 11) First week implementation checklist

- [ ] Create Docker Compose with FastAPI + Postgres + Redis.
- [ ] Implement Strava ingestion endpoint and OAuth token refresh.
- [ ] Store raw JSON + normalized `activity` table.
- [ ] Build `analyze_activity.py` to compute core metrics.
- [ ] Add chat adapter (`/message`) for Telegram/WhatsApp webhook.
- [ ] Implement 5 agent tools and one weekly summary prompt.
- [ ] Add basic dashboard chart for load and FTP trend.

---

If you want, the next step is a concrete repository scaffold with:

- folder structure,
- Docker Compose,
- FastAPI endpoints,
- schema SQL,
- and a minimal tool-calling agent loop.
