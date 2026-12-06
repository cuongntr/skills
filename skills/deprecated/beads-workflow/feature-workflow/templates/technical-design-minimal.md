# <Feature / Service> — Technical Design

> **Fallback template.** Use this ONLY when the project has no `docs/templates/technical-design.md`. If the project provides its own, use that instead.
>
> This skeleton maps to `checklists/design-ready.md`. Keep the always-required core, include only triggered modules, and delete non-applicable sections rather than filling them with theater.
>
> **Tier rule**: a Technical Design says **how**. It does NOT repeat personas / business motivation (link to PRD), and it does NOT contain task ordering, timelines, or per-task DoD (those belong in the Implementation Plan).
>
> **Stack-agnostic**: substitute every bracketed convention (schema, migration tool, auth provider, test stack) with the concrete value read from project context (`AGENTS.md` / `docs/engineering/`).

| Field | Value |
|---|---|
| Status | Draft / Active / Superseded |
| Owner | [name / team] |
| Requirements source | [relative PRD/brief/issue/compatibility-contract link] |
| Related ADRs | [relative links to applicable Active ADRs — check the project's ADR list] |
| Routing decision | [canonical link, or when owner: preset; risks; artifacts/gates; path; exceptions; decided date/owner; supersedes] |

## 1. Boundaries

- **This design owns**: [what is in scope]
- **This design does NOT own**: [what stays elsewhere]

## 2. Architecture

[Component diagram or component + interaction description. Not just a class list. Show where this sits in the larger system.]

## 3. Data Model (when data/persistence changes)

[Entities, fields, relationships. Follow the project's DB conventions (PK type, timestamp type, naming case, soft-delete policy). Note tech-specific gotchas from AGENTS.md (UUID handling, JSON serialization, etc.).]

- **Schema migration**: [version/identifier per the project's migration tool — e.g. Flyway V8, Prisma `20260530_add_x`, Alembic revision].

## 4. API / Consumed Contract (when a contract changes)

[Prefix per project convention — e.g. `/api/<service>/v1/`.]

| Method | Path | Request | Response | Errors |
|---|---|---|---|---|
| GET | … | … | … | [use the project's error envelope convention] |

## 5. Integration & Events (when applicable)

[External calls (other services, auth provider, external APIs), events published/consumed. State "none" if not applicable.]

## 6. Security (when trust/auth/data exposure changes)

- **AuthN**: [auth mode per project auth provider]
- **AuthZ**: [role / scope checks per endpoint]

## 7. Reliability / Caching / Jobs (when applicable)

[Caching, retries, scheduled jobs, idempotency. State explicitly if none.]

## 8. Interaction Flow (when component interaction is not obvious)

[Diagram or concise flow description. Add error/edge-case flows for critical paths; omit for a local implementation with no meaningful interaction flow.]

## 9. Testing Strategy

[Unit + integration, specified per project test convention — in-memory DB / testcontainer / mock. "TBD" counts as a fail.]

## 10. Phase Scope Summary (when delivery is phased)

- **In Phase 1 MVP**: [which REQ-NNN]
- **Deferred to Phase 2**: …

## 11. Backward Compatibility / Migration (when contracts or persisted data change)

- **Preserved contracts**: …
- **Breaking changes + deprecation timeline**: …
- **Migration plan**: [idempotent? data backfill? downtime?]
- **Rollback plan**: …

## 12. Compatibility Guarantee (behavior-preserving refactor only)

- **What stays identical**: … + the evidence (golden tests, contract tests, characterization tests).
- **Migration steps** if old + new run in parallel: …
- **Rollback plan**: …

## 13. Open Questions

| ID | Question | Owner | Status |
|---|---|---|---|
| Q-001 | … | [name] | open / answered / deferred |

## 14. Revision History

| Date | Author | Change |
|---|---|---|
| YYYY-MM-DD | [name] | Created Draft |
