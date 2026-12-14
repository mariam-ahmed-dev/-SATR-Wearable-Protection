# SKILLS INVENTORY

## SATR custom skills (IMPLEMENTED)

| Skill | Source | Status | Purpose | Installed Location |
|---|---|---|---|---|
| satr-system-architect | Custom (SATR) | Created, frontmatter validated | Keep SATR one coherent system: product ecosystem, commerce, devices, Algorithm Lab, analytics, with a hard safety boundary around pneumatics. | .claude/skills/satr-system-architect/ |
| satr-backend-engineer | Custom (SATR) | Created, frontmatter validated | Deliver working, tested, layered backend code with a stable API contract. | .claude/skills/satr-backend-engineer/ |
| satr-frontend-engineer | Custom (SATR) | Created, frontmatter validated | Produce a responsive, accessible, API-integrated UI that never fakes data. | .claude/skills/satr-frontend-engineer/ |
| satr-design-system | Custom (SATR) | Created, frontmatter validated | Keep every SATR surface on-brand, premium and restrained. | .claude/skills/satr-design-system/ |
| satr-arabic-rtl | Custom (SATR) | Created, frontmatter validated | Make Arabic a first-class language, not a late translation. | .claude/skills/satr-arabic-rtl/ |
| satr-database-engineer | Custom (SATR) | Created, frontmatter validated | Keep one normalized, migration-controlled schema covering identity, catalog, commerce, devices, lifecycle, Lab and analytics. | .claude/skills/satr-database-engineer/ |
| satr-security-review | Custom (SATR) | Created, frontmatter validated | Make security implemented and tested, not merely documented. | .claude/skills/satr-security-review/ |
| satr-ai-algorithm-lab | Custom (SATR) | Created, frontmatter validated | Provide an honest, reproducible research workspace that never fabricates performance. | .claude/skills/satr-ai-algorithm-lab/ |
| satr-product-lifecycle | Custom (SATR) | Created, frontmatter validated | Keep product data truthful, family-specific and compatibility-evidenced across the whole customer journey. | .claude/skills/satr-product-lifecycle/ |
| satr-business-kpis | Custom (SATR) | Created, frontmatter validated | Every number on a dashboard is traceable to records or explicitly marked unavailable. | .claude/skills/satr-business-kpis/ |
| satr-testing-qa | Custom (SATR) | Created, frontmatter validated | Make quality evidence real: nothing is marked passed unless executed. | .claude/skills/satr-testing-qa/ |
| satr-devops-deployment | Custom (SATR) | Created, frontmatter validated | Reproducible builds and honest deployment status. | .claude/skills/satr-devops-deployment/ |
| satr-3d-product-experience | Custom (SATR) | Created, frontmatter validated | Show products richly without pretending assets or models exist before they do. | .claude/skills/satr-3d-product-experience/ |
| satr-documentation | Custom (SATR) | Created, frontmatter validated | Keep the project resumable and the frontend team unblocked. | .claude/skills/satr-documentation/ |
| satr-github-delivery | Custom (SATR) | Created, frontmatter validated | Never lose completed work; never overwrite or leak anything. | .claude/skills/satr-github-delivery/ |

## External skills (NOT INSTALLED: no network access in this environment)

Install only after inspecting each repo's listing, license and scripts. Candidate list (classification is a pre-audit proposal, to be confirmed against actual listings):

| Candidate | Source | Class | Reason |
|---|---|---|---|
| Official Anthropic skills (docx, pdf, xlsx, frontend-design, skill-creator) | github.com/anthropics/skills | A/B | Maintained by Anthropic; report/export and UI work |
| web-design-guidelines, react best-practices | github.com/vercel-labs/agent-skills | B | Frontend quality; verify exact names from `npx skills find` |
| FastAPI / SQLAlchemy / Alembic / OWASP skills | search via skills.sh | C | Only adopt if maintained, licensed, and non-duplicating with satr-* skills |
| Three.js / WebGL skills | skills.sh | C | Defer until 3D assets exist |
| Anything requiring unreviewed install scripts or secrets | n/a | D | Reject |

Existing installed skills/plugins in this chat environment: docx, pdf, pptx, xlsx, frontend-design, file-reading, pdf-reading, docs, skill-creator, product-self-knowledge. No .claude/skills/ directory was present (no repository provided).
