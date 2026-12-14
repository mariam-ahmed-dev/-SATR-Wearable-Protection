# SATR Frontend Guidelines
- Brand: tokens in `src/styles/index.css` derived from the official emblem (Deep Teal #073F40, Dark Teal #062E30, Copper #C87545, Ivory #F2EDE4, Graphite #252B2B).
- Typography: Arabic = IBM Plex Sans Arabic (display: Alexandria); English = Inter. Fonts are self-hosted via @fontsource. Arabic display text uses `.t-display` (taller line-height).
- RTL: use logical utilities only (`ms-`, `ps-`, `start-`, `text-end`). Flip directional icons by `dir`. Copy lives in `src/i18n/messages.ts`.
- Themes: `.dark` class on `<html>`; persisted in `satr-theme`; default follows system.
- Nav: max five primary items plus separate account actions.
- Content: never invent specs, prices, certifications or metrics. Pneumatic deployment is ENGINEERING HOLD; no UI may actuate it.
- API: external FastAPI via `VITE_API_BASE_URL` + `/api/v1`; mock data only in a separate, labelled demo service.
- Accessibility: visible focus, semantic landmarks, `prefers-reduced-motion` respected.
