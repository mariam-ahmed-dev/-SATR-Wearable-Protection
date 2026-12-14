# REMAINING TASKS
Next exact action: on a machine with network: `cd backend && pip install -r requirements-dev.txt && pytest -q`. Fix whatever fails (the API layer has never executed).
- [ ] Run pytest; fix API-layer defects (highest risk: dependency version pins, SQLAlchemy relationship loading, FastAPI param validation of `Form(..., pattern=)`).
- [ ] Run `alembic upgrade head` on PostgreSQL; then regenerate 0001 with --autogenerate; test downgrade.
- [ ] Provide information.txt; reconcile scope (commerce/inventory/recycling only if approved).
- [ ] Frontend integration once source exists; EGP/RTL formatting is frontend side.
- [ ] Real datasets through the lab; thresholds are unvalidated defaults.
- [ ] Redis-backed rate limiter and job queue if >1 worker; S3 storage adapter.
- [ ] PDF reports; Draw.io diagrams (12); external skill installs; CI workflow; GitHub push.
