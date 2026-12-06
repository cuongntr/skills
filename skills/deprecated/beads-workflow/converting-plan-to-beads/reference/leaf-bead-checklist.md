# Leaf Bead Checklist

Every implementable leaf bead MUST include the following in its description. This ensures an AI implementer can complete the bead without reading the original execution plan.

## Required always

### 1. Objective
What this bead produces — a concrete deliverable, not a topic.
- ✅ "Add JWT validation middleware to the API gateway that rejects expired tokens with 401"
- ❌ "Authentication work"

### 2. Context
Why this exists and how it serves the larger system. 1–3 sentences.

### 3. Scope
What is in-scope and explicitly what is NOT in scope. Prevents the implementer from doing too much or too little.

### 4. Components Touched
Files, modules, interfaces, or systems affected. Be specific enough that the implementer knows where to start.

### 5. Dependencies / Prerequisites
What must exist before this bead can start, or `none`. Must align with encoded dependency edges.

### 6. Important Assumptions and Constraints
Decisions and project conventions that affect implementation. Use `none beyond linked project conventions` only after checking. Examples:
- "We use library X, not Y, because..."
- "This must be backward-compatible with API v2"
- "Database migrations must be reversible"

### 7. Validation / Definition of Done
How the implementer verifies success. Be specific and appropriate to the bead's scope:
- Unit tests for isolated logic
- Integration tests for cross-component work
- Manual verification steps for UI/UX work
- Type-checking for refactors
- Not every bead needs e2e tests — match validation to risk and scope

### 8. Primary Proof
The cohesive evidence bundle that best proves this bead's outcome. It may include multiple commands when they validate the same outcome; split only when evidence has a distinct environment, timing, owner, or rollback lifecycle.

### 9. Reversibility
State the project-approved revert, disable, or containment path. Do not assume commits, feature flags, or reversible migrations exist. For genuinely irreversible work, name the irreversible point and owning R3 decision/evidence.

### 10. Provenance
Use canonical fields. The `Source` profile is one of:
- Converted leaf: `Source: <implementation-plan>#WP-...`
- Manual lightweight leaf: `Source: <quick-brief>#Tn`
- Incident leaf: `Source: <incident/tracking-id>`

All profiles also include:
- `Requirements: <REQ/AC IDs or N/A>`
- `Design refs: <links/sections or N/A>`
- `Split-from: <original-bead-id>` only when an existing bead was split after creation.

## Required when applicable

### Risks / Gotchas
Include known footguns, edge cases, destructive/irreversible points, security concerns, or prior failure modes only when they affect this leaf. Do not add filler risk text.

### Risk-specific execution context
Copy the minimum relevant migration phase, compatibility window, auth policy, cross-stack ownership, rollout signal, or review requirement into the leaf. Link to the source and include enough local context to execute without opening the plan.

## Execution Atom contract

Every leaf must satisfy all five invariants:

1. **One observable outcome** — one independently reviewable postcondition.
2. **One primary change mode** — one dominant transition such as contract, schema, implementation, adoption, cutover, cleanup, rollout, or discovery; supporting tests/docs may stay with it.
3. **One attributable validation loop** — cohesive evidence whose failures map to this outcome.
4. **One controlled checkpoint** — a project-approved revert, disable, or containment path; genuinely irreversible work names its irreversible point and owning R3 decision/evidence.
5. **Known-enough execution** — no unresolved decision can materially change the approach.

Split only independently reviewable outcomes. Strong triggers are provider/consumer ownership; schema/backfill/cutover/cleanup phases; an **already-authorized** discovery outcome before implementation; implementation versus operational rollout; compatibility seam/adoption/cleanup; cross-repo execution; or evidence with a distinct environment, timing, owner, or rollback lifecycle. An unresolved product, architecture, auth-policy, or design decision not authorized by the plan blocks conversion and returns to its owning artifact. Do not split mechanically by file, layer, line count, or supporting tests. Duration is a warning only: a coherent atom may legitimately run for many hours or longer.

## Template

Use this structure when writing leaf bead descriptions:

```markdown
## Objective
[Concrete deliverable in imperative form]

## Context
[1–3 sentences: why this exists, how it fits the larger system]

## Scope
In scope:
- ...
Out of scope:
- ...

## Components Touched
- [file/module/interface] — [what changes]
- ...

## Dependencies / Prerequisites
- [bead title or ID] must be completed first because [reason]
- ...

## Assumptions / Constraints
- [decision or constraint that affects implementation]
- ...

## Risks / Gotchas (include only when applicable)
- [known pitfall or edge case]

## Validation / Definition of Done
- [specific verification step matched to risk and scope]
- ...

## Primary Proof
[Cohesive evidence bundle for this outcome]

## Reversibility
[Project-approved revert, disable, containment path, or explicit irreversible risk]

## Provenance
Source: [plan path#WP-ID]
Requirements: [REQ/AC IDs or N/A]
Design refs: [links/sections or N/A]
Split-from: [original bead ID; include only for post-creation splits]
```
