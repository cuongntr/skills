# Project Context — What the skill expects

The `feature-workflow` skill is **stack-agnostic**. Every tech-specific detail (build command, migration tool, auth provider, package naming) the skill **does not hard-code** — it reads them from project context.

This file defines **what the skill needs to know about the project** and **how to extract it**.

## When to read

**Once per session**, immediately when the skill is loaded and before deploying any phase. After that, cache it "in your head" to substitute placeholders in checklists.

## Source priority (read in order, stop when you have enough)

| Priority | Source | Expected content |
|---|---|---|
| 1 | `AGENTS.md` (repo root) | Tech stack, build commands, env vars, gotchas, conventions |
| 2 | `docs/AGENTS.md` (if any) | Docs conventions: status lifecycle, naming, directory contract |
| 3 | `docs/adr/` | Accepted/Active architectural decisions |
| 4 | `docs/architecture/overview.md` | High-level diagram + bounded contexts |
| 5 | `docs/engineering/` | Coding/test/db conventions |
| 6 | `docs/templates/` | Existing templates (PRD, design, ADR, runbook, archive-note) |
| 7 | `docs/api/` (if any) | API contracts / OpenAPI specs |
| 8 | Project README / CONTRIBUTING | Fallback |

## Information to extract

Goal: build a mental model sufficient to substitute placeholders. Doesn't need to be exhaustive — just enough not to violate conventions.

### A. Tech stack
- **Language + version** (e.g. Java 21, Node 20, Go 1.22).
- **Main framework** (e.g. Spring Boot 4, Next.js 14, FastAPI).
- **Data access** (e.g. MyBatis-Plus, Prisma, SQLAlchemy).
- **Database** (e.g. PostgreSQL, MySQL, MongoDB).
- **Migration tool** (e.g. Flyway, Liquibase, Prisma Migrate, Alembic, `golang-migrate`).
- **Auth** (e.g. Keycloak OIDC, Auth0, custom JWT).
- **Test stack** (e.g. JUnit + H2, Vitest, Pytest).
- **Build/task runner** (e.g. Gradle, npm/pnpm + Turborepo, Make).

### B. Folder layout
- Source of truth: project's `AGENTS.md` or `docs/AGENTS.md`.
- Need to know:
  - Where PRDs go: `docs/product/`? `docs/product/services/`?
  - Where designs go: `docs/design/`? `docs/design/services/`?
  - Where plans go: `docs/plans/` single file or per-feature folder?
  - Where ADRs go: `docs/adr/`?
  - Where operations/runbooks go?
  - Where API spec goes?
  - Where beads live (`.beads/` at repo root? parent dir? inside `planning/`?).

### C. Notable conventions
- Package/namespace prefix (e.g. `vn.cmctelecom.portal.<service>`, `@portal/...`).
- API path prefix (e.g. `/api/<service>/v1/`).
- Status lifecycle of artifacts (default: Draft → Review → Accepted → Active → Superseded → Archived).
- Database conventions (PK type, timestamp type, naming case, soft-delete policy).
- Test conventions (in-memory? testcontainer? mock?).
- Logging / observability conventions.

### D. Active ADRs
- List which ADR-NNNs are currently Accepted/Active.
- The skill will reference these ADRs when evaluating the `design-ready` gate ("Does the design align with Active ADRs?").

### E. Existing templates
- Inside `docs/templates/`: PRD, design, ADR, runbook, archive-note, …
- The skill prefers using the project's templates; it only provides `change.md` if not present.

## How to handle missing sources

| Missing | Action |
|---|---|
| No `AGENTS.md` | Ask the user 3-5 short questions (tech stack, folder layout, beads location). Propose creating `AGENTS.md` after the first feature wraps. |
| `AGENTS.md` exists but lacks folder layout | Glob `docs/` to infer. Ask user to confirm. |
| No `docs/templates/` | Use this skill's fallback templates in `templates/` (`prd-minimal.md`, `technical-design-minimal.md`, `plan-minimal.md`) — each aligns with its gate and marks conditional modules. Suggest the user promote the filled artifact into a project template for future features. |
| No ADRs | OK — most new projects don't have any. Skip the "link ADR" check in the design-ready gate. |
| Beads not initialized | Ask the user where beads will live. Defer init to the user (the skill does not init for them). |
| Greenfield project, no docs/ structure | Suggest the user look at `references/recommended-layout.md` as a starting point. Don't create — wait for user confirmation. |

## How to use context to substitute placeholders

After reading the context, when the skill runs a checklist or variant file, **mentally substitute** placeholders:

| Placeholder in the skill | Substitute from context (example) |
|---|---|
| "schema migration version" | "Flyway V8", "prisma migration 20260522_add_quota", "Alembic revision a1b2c3" |
| "integration test setup per project guide" | "JUnit + H2 with `@ActiveProfiles(\"test\")`", "Vitest + msw", "pytest + testcontainers" |
| "auth provider config per ADR" | "Keycloak realm Customer/Internal", "Auth0 tenant", "custom JWT issuer" |
| "build command per project" | "`./gradlew :services:<svc>:build`", "`pnpm --filter <pkg> build`", "`go build ./...`" |
| "base package convention" | "`vn.cmctelecom.portal.<service>`", "`@portal/<pkg>`", "`github.com/org/repo/<svc>`" |

When reporting gate results to the user, use the **substituted form** (concrete), not the placeholder.

## When project context changes mid-session

Rare (e.g. the user just added a new ADR, just changed the build tool). Action:
- Re-read the relevant source.
- Update the mental model.
- If the change affects an artifact currently being written → suggest the user revise.

## Anti-patterns

- **Guessing convention instead of reading**: leads to writing PRD/design in the wrong folder, wrong naming. Always read first.
- **Skipping AGENTS.md because it "looks generic"**: AGENTS.md often holds critical gotchas (e.g. "MyBatis-Plus auto-config is broken in SB4").
- **Applying convention from another project**: the skill has no cross-project memory. Each new session must read the current project's context.
- **Asking the user everything instead of reading**: only ask when the source is missing. Read first, ask after.
