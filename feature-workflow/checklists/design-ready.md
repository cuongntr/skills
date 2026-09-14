# Gate: Design Ready

**Gate question**: "Is the Technical Design sufficient for the selected direct or planned delivery path, and aligned with ADRs + conventions?"

The skill self-evaluates. Report concisely to the user.

**Stack-agnostic note**: the "Data Model / API / Test / Auth" sections must be checked against the project's conventions (read from project context — e.g. schema convention, migration tool, auth provider, test strategy). Substitute placeholders with concrete values when reporting the gate.

## Required always

- [ ] **Status** explicit: Draft / Active / Superseded.
- [ ] **Owner** identified.
- [ ] **Routing Decision** linked and consistent with the design modules/gates selected.
- [ ] **Requirements source** linked (PRD, accepted brief/issue, or compatibility contract for behavior-preserving work).
- [ ] **Related ADRs/conventions** linked when applicable; `N/A — no governing ADR found` is valid after checking.
- [ ] **Boundaries**: explicitly state what this design **owns** + what it does **not** own.
- [ ] **Architecture**: has a diagram or component + interaction description. Not just a class list.
- [ ] **Testing Strategy**: evidence matched to behavior and risk; "TBD" fails.
- [ ] **Open Questions** have owner + status; blocking decisions are resolved before planning affected work.
- [ ] **Revision History** updated.

## Required when applicable

Evaluate only modules triggered at Intake. Mark a whole module `N/A — <reason>` once; do not require empty placeholder sections.

- [ ] **Data Model / migration** when persistence changes: entities/schema/relationships, project conventions, migration identity, backfill/cutover/cleanup and irreversible points.
- [ ] **API / consumed contract** when a contract changes: request/response/errors, identified consumers, compatibility/deprecation and consumer/contract proof.
- [ ] **Integration & Events** when another component/provider is involved: ownership, failure semantics, contract.
- [ ] **Security** when trust/auth/authz/data exposure changes: settled authentication/authorization policy, negative evidence and exact review/approval requirement.
- [ ] **Reliability / Caching / Jobs** when relevant: retries, idempotency, consistency, scheduling, observability.
- [ ] **Interaction flow** when component ordering or failure behavior is non-obvious: diagram or concise sequence; include critical error flow.
- [ ] **Phase scope summary** when delivery is phased.
- [ ] **Backward compatibility / migration / rollback or containment** when changing running contracts, persistent data, rollout state, or refactor seams.
- [ ] **R3 decision** for destructive/weak-rollback/coordinated rollout: risk owner, rehearsal selected/declined, rationale and alternative containment/evidence.

## Quality assessment (warnings)

- [ ] Design too long (> 15 pages) — may want to split into sub-designs.
- [ ] No ADR/convention linked → double-check only when the design makes an architectural choice.
- [ ] Interaction flow only shows happy path → add error/edge cases if the path is critical.
- [ ] Changed API/contract is missing error response shape — use the project's error envelope convention.
- [ ] Testing strategy says "TBD" → effectively a fail.

## Smell test — is the Design mixing tiers?

Design is encroaching on PRD if it contains:
- Personas, user journeys (already in the PRD → link).
- Lengthy business motivation (link to PRD).

Design is encroaching on Plan if it contains:
- Implementation task ordering (push to plan).
- Timeline / deadline (push to plan).
- Per-task DoD (push to plan).

Design is encroaching on Convention if it contains:
- Coding standards (already in `docs/engineering/coding-conventions.md` → link).
- Test standards (already in `docs/engineering/testing-guide.md` → link).

## Smell test — does it align with codebase reality?

Substitute per project context:

- [ ] Package/namespace naming follows project convention? (Read AGENTS.md — e.g. base package prefix, module naming.)
- [ ] Tech-specific gotchas from AGENTS.md accounted for? (e.g. Spring Boot 4 + Jackson 3, Prisma client lifecycle, ORM N+1…)
- [ ] Referenced existing config/modules (security, db, serialization) when modifying configuration?
- [ ] Test setup per project convention (in-memory? testcontainer? mock?) specified?

## How to report gate result

```
Gate: design-ready

Required:
  ✓ Link to PRD, link to ADR-002 + ADR-006
  ✓ Data model + schema migration v8 identified
  ✓ API spec (5 endpoints) + sequence diagram (2 flows)
  ✓ MVP scope summary clear
  ✗ Backward compatibility plan missing (consumed contract changes)
  ✗ Testing strategy only says "unit + integration", not specifying in-memory vs prod DB

Warnings:
  - Open Question Q-001 has no owner

Verdict: FAIL (2 required).
Suggestion: add the 2 items above, then move to Implementation Plan.
```
