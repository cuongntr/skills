# Gate: Plan Ready for Beads

**Gate question**: "Is the plan decomposition-ready — can the converter produce a valid bead graph without inventing scope or design?"

This is the **most important gate**. A plan that fails this gate → the converter must guess scope/design → beads drift from intent → rework.

The skill self-evaluates. Report concisely to the user.

## Required always

### Header + metadata
- [ ] **Status** explicit: Draft / Active.
- [ ] **Plan-ready evidence** explicit: `Pending` while evaluating, or a prior `PASS — date — owner` when reassessing an accepted delta. `Status: Active` alone is not proof of gate passage.
- [ ] **Owner**.
- [ ] **Routing Decision** linked and consistent with the plan path/risk modules.
- [ ] **Requirements source** + **Technical Design source** are linked, or each has an explicit justified `N/A` for a behavior-preserving/settled-pattern path.
- [ ] **Link to related ADRs** if the plan executes a new ADR decision.
- [ ] **Phase name explicit**: "Phase 1 MVP" not "MVP".

### MVP-Lock
- [ ] **Phase scope locked**: list REQ/AC IDs, accepted brief/issue criteria, or explicit behavior-preservation contract.
- [ ] **Out of phase**: things the user/team might think are in-phase but actually aren't (e.g. "admin API deferred to Phase 2").
- [ ] **Exit criteria** explicit: what must happen for this phase to be declared done.
- [ ] **Default checkpoint posture** states the project-approved revert, disable, or containment policy for the phase; irreversible points link to their owning R3 decision. WPs repeat only exceptions.

### Work packages
- [ ] Has **stable work packages** (WP-001, WP-002…) — delivery slices, not a flat task list.
- [ ] Each WP has a clear **outcome** (what is delivered, not how).
- [ ] Each WP has **requirement/AC coverage** (REQ/AC IDs, brief/issue acceptance IDs, or justified `N/A` for behavior-preserving work).
- [ ] Each WP has **design refs** (design sections or a concrete existing pattern/code reference; justified `N/A` only when no design choice is required).
- [ ] Each WP has **prerequisites/sequencing** (coarse ordering, not per-bead deps).
- [ ] Each WP has an **exit condition** (what must be true to declare it done).

### Dependencies
- [ ] Real dependency edges between WPs are clear, justified, and acyclic; `none` is valid.
- [ ] Each coarse edge names the producer outcome the dependent WP needs. Exact root/terminal lifting is converter-owned; the plan does not prebuild the leaf graph.

### Risk + open questions
- [ ] Known material risks have mitigations; `none identified` is acceptable after substantive review.
- [ ] Open questions, if any, have owner + status. A question that can materially change scope/design blocks the affected WP.

### Test strategy
- [ ] Test approach for this phase (unit + integration). Specify per the project's test convention (read project context — e.g. in-memory, testcontainer, mock).
- [ ] Mention a minimum acceptable coverage if applicable (e.g. "70% line coverage for the new service").

## Required when applicable

### Non-obvious decomposition boundaries
- [ ] A WP that crosses persistent-state phases, provider/consumer ownership, rollout lifecycle, compatibility seam, cross-repo execution, or distinct evidence/rollback domains identifies that boundary. No hint is required for a straightforward coherent slice.

### Rollback / migration
- [ ] **Migration**: schema migration version (per the project's tool), idempotent, with backfill plan if needed.
- [ ] **Rollback/containment**: a real project-approved path, including irreversible or forward-only points.
- [ ] **Backward compatibility**: required for changed consumed contracts or persisted data, not every brownfield change.

### Public / consumed contract (when one changes)
- [ ] Provider contract and affected consumers identified.
- [ ] Compatibility/deprecation policy and consumer/contract proof defined.

### Auth / security (when the trust/policy boundary changes)
- [ ] Policy/trust boundary settled; unresolved authorization policy blocks conversion.
- [ ] Negative-test evidence and exact required review/approval are stated.

### R3 rollout / destructive or weak-rollback work (when classified R3)
- [ ] Risk owner named; rehearsal is explicitly selected or declined with rationale. If declined, alternative containment/evidence is credible.

### Cross-stack (only applies when the feature touches both FE and BE / multiple stacks)
Reference the project's cross-stack convention if any (e.g. `docs/engineering/cross-stack-workflow.md`).

- [ ] Each WP notes which stack(s) it touches; the converter will label individual beads.
- [ ] Provider/consumer contract baseline is named. When the contract changes, a provider-side contract delta (for example OpenAPI) is sequenced before affected consumer/codegen work.
- [ ] Coarse dependency edges consumer → provider clear. No need for per-field edges, only per-endpoint.
- [ ] Contract definition/validation is a distinct WP only when it is an independent provider checkpoint; ordinary contract tests remain with their implementation outcome.

## Decomposition-readiness check (replaces old "leaf self-contained" check)

The converter must be able to decompose each WP into atomic beads **without inventing scope or design**. Verify:

- [ ] **Blocking decisions resolved**: any design choice that would force a bead to guess (e.g. "which API path", "which DB table", "which error code") is documented in the design or in the WP's design refs.
- [ ] **Non-obvious risk boundaries explicit**: where a hard seam exists, the converter can identify it without the plan prescribing child beads.
- [ ] **Sequencing explicit**: the converter can order beads without guessing — prerequisites and sequencing are stated per WP.
- [ ] **No scope/design invention required**: the converter does not need to decide what the feature does or how it works — that is in the PRD + design. The converter only decides how to slice the work.

## Quality assessment (warnings)

- [ ] Plan > 10 pages → consider splitting into smaller phases.
- [ ] A risky/multi-lifecycle WP has no boundary guidance → add the missing constraint; do not add boilerplate hints to simple WPs.
- [ ] > 8 WPs in 1 phase → phase may be too large, consider splitting Phase 1a + 1b.
- [ ] No dependencies at all → may be missing them; most features have deps.
- [ ] All WPs at the same priority → ordering not yet thought through.

## How to report gate result

```
Gate: plan-ready-for-beads

Required:
  ✓ MVP-lock: REQ-001..REQ-005 in Phase 1 MVP
  ✓ Work packages: 4 WPs (WP-001..WP-004), each with outcome + REQ/AC + design refs
  ✓ Dependencies: 6 edges, no cycle
  ✓ Test strategy: H2 integration, target coverage 75%
  ✗ WP-003 crosses backfill and API cutover but does not state the compatibility/cutover boundary
  ✗ Open question Q-002 (about auth realm) blocks WP-002 but isn't flagged

Decomposition-readiness:
  ✓ Blocking decisions resolved
  ✓ Straightforward WPs need no pre-authored split
  ✗ WP-003: converter would need to invent the backfill/cutover contract

Warnings:
  - 4 WPs in 1 phase is OK

Verdict: FAIL (2 required + 1 decomposition gap).
Suggestion: document WP-003's compatibility/cutover boundary, flag Q-002 on WP-002. Then invoke `converting-plan-to-beads`.
```

## PASS transition (mandatory before handoff)

When verdict = PASS:
1. Set `Status: Active`.
2. Set `Plan-ready: PASS — YYYY-MM-DD — <owner>`.
3. Append a revision-history entry recording activation/frozen phase scope.
4. Then invoke `converting-plan-to-beads` per `references/beads-handoff.md`.

Do not treat a manually set `Status: Active` as equivalent to this transition.
