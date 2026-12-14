# SATR status (final execution run)

| Item | Status |
|---|---|
| Backend pytest (32 tests, SQLite) | PASSED |
| `.test` email fixtures fixed (test data -> example.com; production validation unchanged) | PASSED |
| NaN telemetry test fixed (raw JSON body) | PASSED |
| Alembic 0001 rewritten as explicit DDL; upgrade/downgrade/upgrade + `alembic check` on SQLite | PASSED |
| Alembic / app on PostgreSQL | NOT TESTED (no PostgreSQL in the build environment) |
| Frontend `tsc -b` and `pnpm build` | PASSED |
| Frontend -> backend integration (login, datasets, experiments, devices, KPIs) | IMPLEMENTED, NOT TESTED against a running backend |
| Browser QA (console, RTL/LTR, themes, responsive) | NOT RUN (preview tooling quota exhausted) |
| Algorithm Lab simulated experiment | IMPLEMENTED, SIMULATED data, not browser-verified |
| New product renders / GLB model | NOT DONE (existing hero + exploded assets reused; no valid GLB exists) |
| Pricing | BOM listed; all prices NOT AVAILABLE (no quotations supplied) |
| Pneumatic deployment | DISABLED; no code path exists |
| Rate limiting | in-memory only; not distributed-production ready |
| GitHub push | NOT PERFORMED |
