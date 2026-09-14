# Readiness Checklist — Bead Implementation Audit

Audit each leaf bead in scope against these criteria. Focus on **structural sizing** and **dependency correctness** first — these are the most common and costly issues.

## 1. Self-Containedness
Could an AI implementer complete this bead without reading the original plan?
- Is there enough context about WHY this work exists and HOW it fits the larger system?
- If not → add compressed authoritative context to the bead description. Do not hide required execution context only in comments.

## 2. Concrete Output
Does the bead specify a concrete deliverable?
- Files changed, API added, behavior implemented, etc.
- If it just names a topic → rewrite into an action-bead with a specific deliverable.

## 3. Scope Clarity
Is in-scope vs out-of-scope explicit?
- Could an implementer accidentally do too much or too little?
- If unclear → add explicit scope boundaries.

## 4. Dependency Correctness
- **Verify edges, not just prose.** Run `<tool> dep tree <id>` / `<tool> ready` — an intended edge may be missing from the graph even if the bead text implies it (graph-JSON `deps` can be silently dropped at creation).
- Are there hidden dependencies buried in prose that should be edges?
- Are there false dependencies that block parallelism unnecessarily?
- If any → fix with `<tool> dep add` / `dep remove`.

## 5. Implementation Context
- Are touched files, modules, interfaces, or systems mentioned?
- Are important assumptions and constraints documented?
- If missing → add the relevant details.

## 6. Validation / Definition of Done
Does each leaf define a cohesive evidence bundle appropriate to its outcome and risk?
- High risk may need unit, integration, negative, or rollback evidence.
- Medium risk needs relevant behavioral validation.
- Low risk may need type-checking or manual verification.
- Keep supporting evidence with the implementation outcome. Split validation only for a distinct environment, timing window, owner, or rollback lifecycle.

### Required fields
- **Primary Proof** — the explicit cohesive evidence bundle that best proves the outcome.
- **Reversibility** — the explicit project-approved revert, disable, or containment path; genuinely irreversible work names its irreversible point and owning R3 decision/evidence.

Missing either field fails implementation readiness; do not infer it from generic DoD prose.

## 7. Size / Atomicity
- **Too large:** multiple independently reviewable outcomes or checkpoints → mandatory structural split.
- **Too trivial:** no independent outcome/validation value → merge into a related bead.
- Do not use file count, line count, code layer, or supporting tests/docs alone as split criteria.

## 8. Execution Atom Invariants (required always)
- **One outcome** — one observable postcondition.
- **Primary change mode** — one dominant lifecycle transition; supporting work may stay with it.
- **Attributable validation** — cohesive evidence whose failures map to this outcome.
- **Controlled checkpoint** — project-approved revert, disable, or containment path; genuinely irreversible work names its irreversible point and owning R3 decision/evidence.
- **Known-enough** — no unresolved decision can materially change the approach.

Duration is a warning, not an invariant. A coherent atom may take a full day or longer; split only when it contains independently reviewable outcomes or lifecycle/evidence boundaries.

## 9. Risk Notes (required when applicable)
- If there's a known footgun, edge case, or tricky area → ensure it's documented.
- If no risks → don't add filler risk notes.

## 10. Canonical Provenance
Every implementable leaf must identify its source profile:
- Converted leaf: `Source: <implementation-plan>#WP-...`
- Manual lightweight leaf: `Source: <quick-brief>#Tn`
- Incident leaf: `Source: <incident/tracking-id>`

Every profile must also contain:
- `Requirements: <REQ/AC IDs or N/A>`
- `Design refs: <links/sections or N/A>`
- `Split-from: <original-id>` only for an existing bead split after creation.

Missing provenance fails implementation readiness; repair it from the plan/design or report that the source cannot be established.

## Verdict Determination

| Verdict | Criteria | Check |
|---|---|---|
| **Dependency-ready** | Actual prerequisite edges are satisfied | Installed-tool graph/ready inspection |
| **Implementation-ready** | All checklist items, canonical provenance, and Execution Atom invariants pass | Converter validation, targeted audit, or implementer preflight |

A successful converter audit establishes implementation readiness. Re-audit exceptions, legacy graphs, and changed beads/frontiers.
