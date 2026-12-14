# CLAUDE.md

Start here. Then read PROJECT_CONTEXT.md, IMPLEMENTATION_STATUS.md, REMAINING_TASKS.md, RECOVERY_CHECKPOINT.md.

Rules: inspect before modifying; preserve working code; never fabricate status, data, specs or metrics; never add any actuation pathway; label everything (see PROJECT_CONTEXT.md); one module at a time, test, update status files, commit.
Skills live in .claude/skills/ (15 satr-* skills). Use the one matching the task; several may apply.
Backend lives in backend/ (see backend/README.md). Run `python -m unittest tests.test_core` for offline-verifiable logic.
Low on budget: stop new features, save, run tests, update status files, commit, ZIP.
