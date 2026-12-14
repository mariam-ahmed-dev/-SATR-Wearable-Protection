# ARCHITECTURE DECISIONS

## ADR-001 Central context file (2026-12-12)
Decision: one PROJECT_CONTEXT.md referenced by all skills. Why: avoids duplicating the spec in 15 places. Consequence: skills use a relative path (../../../PROJECT_CONTEXT.md), so they work as a project-level `.claude/skills/` tree, not as standalone packaged skills.

## ADR-002 Pneumatics modeled but inert (2026-12-12)
Decision: schema may hold components, compatibility and maintenance for pneumatic parts, flagged HOLD; no actuation commands exist anywhere. Why: BOM V1 and D-01 place the subsystem on engineering hold.
