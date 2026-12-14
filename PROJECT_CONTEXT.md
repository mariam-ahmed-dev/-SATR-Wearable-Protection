# SATR PROJECT CONTEXT

Single source of truth referenced by every SATR skill. Update here, not in each skill.

## Identity
SATR: Egyptian-origin smart protection technology. Essence: "Protection Through Intelligence." Primary market Egypt; languages ar-EG (primary) and en; currency EGP.
Palette: Obsidian #20272B, Nile Teal #087F83, Copper #A75E3B, Sandstone #D7BD91, Papyrus #F4EBDD. Fonts: Manrope (en), IBM Plex Sans Arabic (ar). Egyptian influence is subtle.

## Product families
- SATR Hip (CONFIRMED, primary): hip protection. Zones: left lateral, right lateral. Posterior/rear is PROPOSED (the D-01 proposal baseline has no posterior zone). Maturity: research/bench prototype.
- SATR Vest (PLANNED), SATR Sports / Cycling / Motorcycle (CONCEPT): independent specs. Never reuse Hip specs.

## Evidence baseline (from uploaded documents)
- BOM V1 (2026-12-07): bench prototype BOM. ESP32 DevKitC/WROOM-32E, GY-521 MPU-6050 (I2C 0x68/0x69; SDA GPIO21, SCL GPIO22, INT GPIO27), optional SW-420, LEDs, buzzer via transistor, USB power bank. Webbing, outer textile, TPU samples, EVA, enclosure. Prices and stock NOT stated; get dated quotes.
- D-01 Proposal V0.2: 100 Hz target sampling, 115200 baud USB serial, LIVE/RECORDED/SIMULATED modes, 70/15/15 split as starting proposal only, 0 wearer inflation tests, gates G1-G6, decisions DEC-01..20.
- Conflict to resolve: platform prompts mention posterior protection and CO2/airpacks as products; BOM/D-01 place the whole pneumatic subsystem on ENGINEERING HOLD. Resolution: model them in the schema as HOLD/not-purchasable until a validated configuration exists.

## Safety boundary (non-negotiable)
No API, dashboard, job or model may command pumps, valves, cartridges or deployment. Experimental ML never triggers physical action. Pneumatic subsystem stays HOLD pending separate engineering safety review. No clinical, certification, or fall-prevention claims. Prototype firmware outputs are LED/buzzer/log only.

## Status labels
CONFIRMED, IMPLEMENTED, PROPOSED, ESTIMATED, SIMULATED, NOT VERIFIED, HOLD. Data origin: LIVE/HARDWARE, RECORDED/UPLOADED, SIMULATED/SYNTHETIC, DEMO.

## Target stack (PROPOSED unless existing code says otherwise)
FastAPI, PostgreSQL, SQLAlchemy, Alembic, Pydantic, JWT + rotating refresh tokens, Argon2id, Pytest, Docker, OpenAPI. Frontend: React 19 + Vite + TypeScript (existing preview per D-01). Storage behind an abstraction. Frontend on Vercel; backend hosted separately.

## Module map
auth/users, catalog, commerce, devices/telemetry, lifecycle (inventory, maintenance, returns, recycling), algorithm-lab, analytics/reports, media.

## Team (from D-01)
Mariam Ahmed (architecture, UI/UX lead), Shahd (frontend), Mariam Hisham (algorithms), Fatma (ML), Nour (embedded).
