# Gate: PRD Ready

**Gate question**: "Does the PRD have enough context to enter the next artifact or delivery path selected at Intake?"

The `feature-workflow` skill self-evaluates this checklist based on the written PRD. Report concisely to the user (see `references/decision-gates.md`). Do not force the user to answer line by line.

## Required always (failing any item = gate fail)

- [ ] **Status** is explicit: Draft / Review / Accepted (not empty).
- [ ] A materially amended previously-Accepted PRD remains **Review** until this gate and required approval complete; it is not labeled Accepted while amendment review is pending.
- [ ] **Owner** identified (name / team), not a permanent "TBD".
- [ ] **Routing Decision** is persisted here or linked and is consistent with the PRD/gates selected.
- [ ] **Context**: business problem is clear, not generic. After reading, the reader understands "why now".
- [ ] **Goals** have measurable or observable success evidence; a numeric metric is required when the stated product/operational outcome supports one.
- [ ] **Out of scope** is explicit (≥ 1 item). If there is genuinely nothing out-of-scope, state "none" + reason.
- [ ] **Functional requirements**: have `REQ-NNN` IDs, have priority, have concrete **acceptance criteria** (not "feature works").
- [ ] **Non-functional requirements**: cover at least performance/security/availability at the applicable level (may be "no specific requirement", but must be stated).
- [ ] **Boundaries & Dependencies**: list dependent external services/features; explicitly state what this feature does NOT own.
- [ ] **Roadmap phase**: use explicit names `Phase 1 MVP`, `Phase 2 MVP` (not bare "MVP"). Each phase has **exit criteria**.
- [ ] **Open Questions**: each has owner + status (can be "open", "answered", "deferred").
- [ ] **Revision History**: has a creation entry + (if updated) subsequent entries.

## Required when applicable

- [ ] **Personas / affected actors**: required when user/operator behavior or competing needs shape scope; include concrete context, goal, and pain point.
- [ ] **User / operational journeys**: required when acceptance depends on an end-to-end flow rather than isolated system behavior.

For a purely internal platform capability with requirements already owned by a known team, mark these modules `N/A — <reason>` once. Do not invent personas or narrative journeys to satisfy format.

## Quality assessment (warnings, do not block)

Warnings ≠ fail, but suggest improvements:

- [ ] PRD too short (< 1 page) — may be sloppy.
- [ ] PRD too long (> 8 pages) — may be mixing tiers (containing technical solutions).
- [ ] AC of the form "the system shall ..." are too generic — make them concrete scenarios.
- [ ] Open Questions all "TBD" without owners — will block design later.
- [ ] Personas duplicate those in an existing service-level PRD — link instead of copy.

## Smell test — is the PRD mixing tiers?

The PRD is encroaching on Technical Design if it contains:
- Concrete schemas (table, column, type) → push to design.
- Endpoint signatures (URL pattern, request/response shape) → push to design.
- Class names / package structure → push to design.
- Technology choices (e.g. "use PostgreSQL" — already has ADR / convention) → link, don't decide in the PRD.

If you find tier mixing → propose to the user to split the technical part into the Technical Design (done in the next phase).

## How to report gate result

```
Gate: prd-ready

Required:
  ✓ Status, Owner, Context, Goals+metric
  ✓ Personas (2), User journeys (3)
  ✓ REQ-001 through REQ-006 have concrete AC
  ✗ Phase roadmap uses bare "MVP" — change to "Phase 1 MVP"
  ✗ Open Questions Q-002 and Q-003 have no owner

Warnings:
  - REQ-003 AC is a bit generic ("user can login") — propose concrete scenarios

Verdict: FAIL (2 required).
Suggestion: fix the 2 items above + consider warnings, then move to Technical Design.
```
