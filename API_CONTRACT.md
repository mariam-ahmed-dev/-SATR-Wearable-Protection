# API CONTRACT (v1) — implemented endpoints only
Auth column: P=public, U=any signed-in user, perm=permission required (see backend/satr_core/rbac.py), D=X-Device-Key.

| Method | Path | Auth | Notes |
|---|---|---|---|
| POST | /auth/register | P | role=customer; password >=10 chars |
| POST | /auth/login | P | rate-limited per ip+email; returns access+refresh |
| POST | /auth/refresh | P | rotates refresh token; reuse revokes all |
| POST | /auth/logout | U | body: refresh_token |
| GET | /auth/me | U | |
| GET | /users | users:read | page,page_size,q,role |
| PATCH | /users/{id}/role | users:manage | audited; no self-change |
| PATCH | /users/{id}/active?active= | users:manage | |
| GET | /products | P | published only unless products:write; q,family,maturity,sort,lang |
| GET | /products/{slug} | P | specs (with evidence_status) + components |
| POST/PATCH | /products, /products/{slug} | products:write | purchasable requires maturity=released |
| PUT | /products/{slug}/specs | products:write | upsert by key |
| POST | /products/{slug}/media | media:write | multipart; png/jpeg/webp/svg/glb/mp4; magic-byte checked |
| GET | /media/{id}/file | P (public+published) | nosniff; SVG sandboxed |
| POST | /devices | devices:register | returns device_key ONCE |
| GET | /devices, /devices/{id} | U | owner / granted caregiver / read_all |
| POST | /devices/{id}/telemetry | D | <=1000 samples; source_mode LIVE/RECORDED/SIMULATED; only LIVE marks online |
| POST | /devices/{id}/events | D | |
| GET | /devices/{id}/telemetry, /events | access rules above | |
| POST/DELETE | /devices/{id}/grants[/{gid}] | owner | caregiver must hold caregiver role |
| POST | /devices/{id}/maintenance | maintenance:create | |
| GET/PATCH | /maintenance[/{id}] | maintenance:manage | |
| POST | /lab/datasets | datasets:write | multipart CSV; origin REAL/RECORDED/SIMULATED; creates new version if name exists |
| GET | /lab/datasets | datasets:read | |
| GET | /lab/datasets/{id}/versions/{v}/quality | datasets:read | full data-quality report |
| GET | /lab/datasets/{id}/versions/{v}/signal | datasets:read | max_points,lowpass_hz,start_ms,end_ms |
| GET/POST | /lab/algorithms, /lab/algorithms/{key}/versions | algorithms:read/write | `executable` flag |
| POST/GET | /lab/experiments, /lab/experiments/{id}, /lab/experiments/compare?ids=1,2 | experiments:run/read | synchronous run |
| GET | /kpis?date_from&date_to&group | kpis:read | each KPI: definition, formula, source, status |
| GET | /reports/kpis.csv | reports:read | UTF-8 BOM for Excel |

Errors: 401 unauthorized, 403 forbidden, 404 not_found, 409 conflict/dataset_rejected, 413 file_too_large, 415 unsupported_file, 422 validation_error/no_runner, 429 rate_limited.
NOT implemented: PDF export, commerce/orders/payments, inventory, recycling, refresh-token listing, background jobs.
