# <Feature> — Implementation Plan

> **Fallback template.** Use this ONLY when the project has no plan template. Plans are usually free-form Markdown, but this skeleton maps to `checklists/plan-ready-for-beads.md` — the most important gate. A plan that fills these sections produces a decomposition-ready plan for bead conversion. Delete this quote block once filled.
>
> **Tier rule**: a plan says **execution order + work packages + dependencies + locked scope**. It does NOT repeat design content (link to it). Beads are the execution layer of this plan, not a replacement for it. A work package maps 1:N beads; the converter splits it — this is not scope drift.

| Field | Value |
|---|---|
| Status | Draft / Active |
| Plan-ready | Pending / PASS — YYYY-MM-DD — [owner] |
| Owner | [name / team] |
| Routing decision | [canonical link, or when owner: preset; risks; artifacts/gates; path; exceptions; decided date/owner; supersedes] |
| Source PRD / requirements | [relative link or `N/A — <reason>`] |
| Source Technical Design | [relative link or `N/A — settled local pattern / no design triggered`] |
| Related ADRs | [relative links, if this plan executes a new ADR decision] |
| Phase | Phase 1 MVP / Phase 2 MVP … (never bare "MVP") |

## 1. MVP-Lock

- **In this phase**: [REQ/AC IDs, brief/issue acceptance IDs, or explicit behavior-preservation contract]
- **Out of this phase**: [things people might assume are in-scope but aren't — prevents creep]
- **Exit criteria**: [what must be true to declare this phase done]
- **Default checkpoint posture**: [project-approved revert/disable/containment policy for this phase; name irreversible points and owning R3 decision]

> After this section is approved, scope is not added without a delta-change (`templates/change.md`).

## 2. Work Packages

> Structure: stable work packages (WP-001, WP-002…), not a flat task graph. Each WP maps 1:N beads — the converter owns exact atomic slicing and dependency edges. Describe delivery boundaries; do not pre-author the child beads.

### WP-001: <name>

- **Outcome**: [what is delivered — 1-3 sentences]
- **Requirement / AC coverage**: [REQ/AC IDs, issue/brief acceptance IDs, or `N/A — behavior-preserving refactor`]
- **Design refs**: [relative links/sections, or `N/A — existing pattern at <code/doc ref>`]
- **Prerequisites**: [other WP IDs this depends on, or "none"]
- **Sequencing**: [only coarse ordering that affects delivery; exact leaf edges belong to the converter]
- **Risk boundaries / decomposition hints** *(only when non-obvious)*: [persistent-state phases, provider/consumer seam, rollout boundary, distinct evidence/rollback domain, or an explicit reason to keep one coherent outcome]
- **Exit condition**: [what must be true for this WP to be declared done — e.g. "all REQ-00X AC pass, migration applied on staging"]

### WP-002: <name>

...

## 3. Dependencies

| Edge | Reason |
|---|---|
| WP-002 depends on WP-001 | [why] |

> Include only real prerequisite edges and why the producer output is required. `None` is valid. Exact leaf-edge lifting belongs to the converter; the plan identifies the required producer outcome, not every future root/terminal node.

## 4. Test Strategy

[Unit + integration, per project test convention (in-memory / testcontainer / mock). Minimum coverage target if the plan commits one — e.g. "75% line coverage for the new service".]

## 5. Risk Modules (include only when triggered)

- **Data / migration**: [expand/backfill/cutover/cleanup order, compatibility window, verification, irreversible points]
- **Public contract / consumers**: [provider-first contract, compatibility/deprecation, consumer proof]
- **Auth / security**: [policy boundary, negative evidence, required review]
- **Rollout / containment**: [activation sequence, rollback or forward-fix/containment path, decision signals]
- **R3 decision**: [risk owner; rehearsal selected/declined; rationale; alternative containment/evidence when declined]

## 6. Cross-Stack (only if the feature touches multiple stacks)

- Each WP should note which stack(s) it touches; the converter will label individual beads `stack:fe` / `stack:be` / `stack:both`.
- Name the provider/consumer contract baseline. When it changes, sequence the provider-side contract delta (for example OpenAPI) before affected consumer/codegen work.
- Contract definition/validation may be its own WP when it is an independent provider checkpoint. Ordinary contract-related tests stay with the implementation outcome; exact leaf placement belongs to the converter.
- Reference the project's cross-stack convention doc if any (e.g. `docs/engineering/cross-stack-workflow.md`).

## 7. Risks & Open Questions (when present)

| ID | Risk / Question | Mitigation / Owner | Status |
|---|---|---|---|
| R-001 | … | … | … |
| Q-001 | … | [owner] | open / answered — flag any WP this blocks |

> Do not add filler rows. A question that can materially change scope or architecture blocks conversion for the affected WP.

## 8. Revision History

| Date | Author | Change |
|---|---|---|
| YYYY-MM-DD | [name] | Created Draft |
