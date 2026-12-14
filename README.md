# SATR Backend

FastAPI + SQLAlchemy 2 + Alembic + PostgreSQL. API base: `/api/v1`. Docs: `/api/v1/docs`. Health: `/health`.
Safety: analysis/monitoring only. No endpoint can command inflation, pumps, valves or cartridges (enforced by a static test and a route test).

## Run
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env            # set SATR_SECRET_KEY, SATR_DATABASE_URL
alembic upgrade head
SATR_SEED_ADMIN_EMAIL=you@example.com SATR_SEED_ADMIN_PASSWORD='at-least-12-chars' python scripts/seed.py
uvicorn app.main:app --reload
```
Docker: `POSTGRES_PASSWORD=... SATR_SECRET_KEY=... docker compose up --build` then run the seed inside the `api` container.

## Tests
```bash
python -m unittest tests.test_core   # framework-free logic; needs numpy/pandas/scipy only
pytest -q                            # full suite incl. API tests (SQLite); needs requirements-dev.txt
```

## Layout
`satr_core/` pure logic (CSV validation, signal, detector, metrics, RBAC) · `app/` API, models, services · `alembic/` migrations · `scripts/seed.py`.

## Conventions
Lists: `{"data":[...],"meta":{"page","page_size","total"}}`. Errors: `{"error":{"code","message","details"}}`; message language from `?lang=ar|en` or `Accept-Language` (default Arabic). Auth: `Authorization: Bearer <access>`; devices: `X-Device-Key`.
Product responses carry `name`/`summary`/`label` in the requested language plus `name_en`/`name_ar`. Currency (EGP) formatting is a frontend concern; no prices exist in this backend.

## Scope decisions
`information.txt` was NOT available; scope follows BOM V1 + D-01 V0.2. Commerce (cart/orders/payments), inventory and recycling are NOT implemented (no approved spec); their KPIs return `UNAVAILABLE`. Only the SATR Hip family is seeded. Pneumatic components are seeded as `ENGINEERING_HOLD`, never purchasable (DB check constraints).
