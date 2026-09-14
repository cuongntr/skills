# <Feature / Service> — PRD

> **Fallback template.** Use this ONLY when the project has no `docs/templates/prd.md`. If the project provides its own PRD template, use that instead.
>
> This skeleton maps to `checklists/prd-ready.md`. Personas and journeys are required for user-facing/discovery work; for an internal platform capability, include affected actors or an operational journey only when they shape acceptance.
>
> **Tier rule**: a PRD says **what + why + for whom**. It does NOT contain schemas, endpoint signatures, class/package names, or technology choices — those belong in the Technical Design (link, don't decide here).

| Field | Value |
|---|---|
| Status | Draft / Review / Accepted |
| Owner | [name / team — not a permanent "TBD"] |
| Created | YYYY-MM-DD |
| Related service PRD | [relative link, if this extends an existing service PRD] |
| Routing decision | [canonical link, or when owner: preset; risks; artifacts/gates; path; exceptions; decided date/owner; supersedes] |

## 1. Context

[The business problem. Why now? After reading this, a reader should understand the motivation without already knowing the feature. Be specific, not generic.]

## 2. Goals & Success Metrics

- **Goal**: [outcome, not output]
- **Success evidence**: [measurable outcome or observable acceptance signal; use a numeric target when the product/operational goal supports one]

## 3. Out of Scope

- [≥ 1 explicit non-goal. If genuinely nothing is out of scope, write "none" + the reason.]

## 4. Personas / Affected Actors (when behavior or competing needs matter)

- **<Persona name>**: context, goal, pain point. [Concrete — not just "user" / "admin".]

## 5. User / Operational Journeys (when acceptance spans a flow)

- **<Journey name>**: [≥ 1 end-to-end journey, narrative form — trigger → steps → outcome. Not a bare bullet list.]

## 6. Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| REQ-001 | [what the system must do] | P1/P2 | [concrete, testable scenario — not "feature works"] |
| REQ-002 | … | … | … |

## 7. Non-Functional Requirements

[Cover at least performance / security / availability at the applicable level. "No specific requirement" is acceptable — but state it explicitly, don't leave blank.]

## 8. Boundaries & Dependencies

- **Depends on**: [external services / features this relies on]
- **Does NOT own**: [explicitly state what is out of this feature's responsibility]

## 9. Roadmap

| Phase | Scope | Exit criteria |
|---|---|---|
| Phase 1 MVP | [thin, demoable slice] | [what must be true to call this phase done] |
| Phase 2 MVP | [deferred scope] | … |

> Use explicit phase names ("Phase 1 MVP"), never bare "MVP".

## 10. Open Questions

| ID | Question | Owner | Status |
|---|---|---|---|
| Q-001 | … | [name] | open / answered / deferred |

## 11. Revision History

| Date | Author | Change |
|---|---|---|
| YYYY-MM-DD | [name] | Created Draft |
