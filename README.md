# SATR — Protection Through Intelligence

Egyptian-origin smart wearable protection platform. **SATR Hip** is the primary product (confirmed zones: left and right lateral hip). **SATR Vest** is a concept only. The pneumatic subsystem is under **ENGINEERING HOLD**: no UI, API or algorithm can activate pumps, valves, cartridges or inflation. SATR makes no clinical, fall-prevention or fracture-prevention claims.

## Layout
```
/                 React 19 + TypeScript + Vite + Tailwind 4 frontend (src/, public/)
backend/          FastAPI + SQLAlchemy + Alembic + satr_core (signal processing, detector, metrics)
docs/             Project handoff docs, API contract, openapi.json (exported from the running app)
.claude/skills/   SATR engineering skills (project conventions)
```

## Frontend
```
pnpm install
cp .env.example .env      # optional; the API URL can also be set at /platform#status
pnpm dev                  # http://localhost:5173
pnpm build
```
Pages: Home, Products (Hip / Vest concept), Technology, Platform (live status panel), **Algorithm Lab** (`/lab`), **Devices & KPIs** (`/dashboard`), **Cost & pricing** (`/pricing`), Account (`/account`), Support. Arabic-first RTL + English LTR, light/dark/system themes.

Platform status uses a real `GET /health` probe and keeps *configured / reachable / authenticated / device connected / data available* as separate states.

## Backend
```
cd backend
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env      # set SATR_SECRET_KEY (python -c "import secrets;print(secrets.token_urlsafe(48))") and DB URL
alembic upgrade head
SATR_SEED_ADMIN_EMAIL=you@example.com SATR_SEED_ADMIN_PASSWORD='long-password' python scripts/seed.py
uvicorn app.main:app --reload     # docs: /api/v1/docs, contract: /api/v1/openapi.json
pytest -q
```
Set `SATR_CORS_ORIGINS` to the frontend origin. Docker: `POSTGRES_PASSWORD=... SATR_SECRET_KEY=... docker compose up --build`.

## Algorithm Lab
- Pipeline: acquisition → CSV validation → preprocessing (optional low-pass, SMV) → window features → rule-based detector → events → metrics.
- The only runnable algorithm is `threshold_impact@1.0`: **rule-based, experimental, not machine learning, not validated**. Supervised learning and anomaly detection are listed as *planned*.
- Metrics (confusion matrix, precision, recall, F1, FPR, FNR) are computed only when labels exist; otherwise `N/A` with a reason.
- Every dataset/event carries an origin: LIVE (`REAL` in the API), RECORDED or SIMULATED. The "Experiment (simulated)" tab runs the detector rules in-browser on a seeded synthetic signal and is always labelled SIMULATED.

## Pricing
`/pricing` lists BOM V1. No quotations or suppliers were supplied, so every price is *Not available*; the selling price is *PROPOSED — NOT APPROVED / under evaluation*. The scenario calculator uses only user-entered numbers and stores nothing.

## Status & honesty
See `docs/IMPLEMENTATION_STATUS.md` and `STATUS.md`. Never commit `.env`, secrets or credentials.
