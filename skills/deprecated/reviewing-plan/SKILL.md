---
name: reviewing-plan
description: "Reviews and directly improves execution plans for bead-conversion readiness. Edits the plan in place for high-confidence blocker/important fixes, leaves optional or uncertain changes for the user. Use when a plan needs critical review, sequencing cleanup, risk reduction, or multi-pass refinement."
argument-hint: "Path to the execution plan to review and improve"
metadata:
  internal: true
---

# Reviewing Plan — Direct Plan Improvement

Review an execution plan and improve it in place so it is ready for bead conversion.

Default behavior:
- Edit the plan directly — do not create `*-review.md` files
- Do not commit changes
- Apply only high-confidence blocker and important fixes
- Leave optional, speculative, or uncertain suggestions in the final response

The direct-edit default applies to Draft/unfrozen plans. Artifact lifecycle rules override it: review an Active/frozen `feature-workflow` plan read-only and route approved changes through its delta-change lifecycle.

## Workflow

1. Read the full plan and determine its lifecycle status before making any edits
2. If prior review summaries or visible prior-pass changes exist, skim them to avoid duplicate churn
3. Assess the plan using the review lenses below
   - When the plan comes from `feature-workflow`, treat `feature-workflow/checklists/plan-ready-for-beads.md` as the authoritative converter-input contract
4. Classify findings: `blocker` | `important` | `optional`
5. Edit the plan in place for high-confidence blocker and important findings
6. Do not apply optional or speculative changes
7. Mentally review the resulting diff before responding
8. Output a concise summary (see Final Response below)

## Review Lenses

### Scope and intent
Goals, non-goals, MVP boundaries, product/UX flow where relevant. Does the plan avoid speculative expansion?

### Architecture and integration boundaries
Components, ownership, interfaces, data contracts, migrations, external dependencies, security-sensitive boundaries.

### Sequencing and dependencies
Ordering, prerequisites, rollout stages, migration order, parallelization. Do later steps depend on undefined earlier work?

### Reliability, operations, and safety
Failure handling, rollback, idempotency, consistency, concurrency, observability, recovery, operational validation.

### Validation and conversion readiness
Acceptance criteria, test strategy, stable work-package outcomes/source refs, coarse prerequisites, and non-obvious safety boundaries. Can the converter create self-contained leaves without inventing scope or design? Do not require the plan to pre-author leaf tasks, exact graph edges, or boilerplate decomposition hints.

## Severity Handling

### Apply directly
Blocker and important fixes when the correct change is clear from the plan context:
- Missing prerequisite steps
- Unsafe sequencing
- Unclear or missing acceptance criteria
- Validation gaps for critical phases
- Work packages lacking enough authoritative context for safe conversion
- Rollback, compatibility, security, or migration gaps when those risks apply to the chosen design

### Do not apply — list in response instead
Changes that:
- Alter the MVP scope or introduce new goals
- Introduce a new architecture or infrastructure
- Require product/business judgment
- Are nice-to-have improvements
- Are based on uncertain assumptions

## Edit Discipline

- Preserve the plan's core intent and MVP scope
- Make the smallest coherent edit that resolves the issue
- Merge overlapping fixes into one coherent edit, do not scatter duplicate notes
- Prefer tightening and restructuring existing content over appending new sections
- Do not add speculative future work
- Do not choose between major architectural alternatives unless the plan already makes the choice clear
- If a decision is required before bead conversion, add a concise open-decision note rather than inventing an answer
- If the plan is already strong, make no changes and say it is ready

## Multi-Pass Behavior

When this is one of several review passes (possibly by different AI models):
- Treat the current plan as the source of truth
- Avoid reintroducing already-resolved feedback
- Make fewer, higher-value edits as the plan converges
- Watch for accumulated bloat, duplicated acceptance criteria, or scope drift from prior passes
- Do not edit just to make this pass appear useful — if the plan is bead-ready, say so

## Stop or Escalate

Do not edit and instead surface as unresolved blockers when:
- The plan's core goal is contradictory or missing
- Fixing the issue would require a large rewrite beyond review scope
- Multiple valid architecture paths exist with meaningfully different trade-offs
- The plan depends on unknown business or product decisions
- Security, data-loss, or migration risk is high and underspecified

## Review-Only Exception

If the user explicitly asks for review only, or if direct editing would require resolving major uncertain decisions: do not modify the plan. Provide a concise in-chat review with blocker/important/optional findings instead.

## Final Response

After editing, respond with:

- **Readiness verdict**: Ready for bead conversion | Ready after user resolves [decisions] | Not ready
- **Applied changes**: concise bullets of what was edited and why
- **Unresolved blockers / open decisions**: only if any remain
- **Optional suggestions not applied**: only if genuinely useful
- **Suggested next step**: convert to beads, run another pass, or resolve open decisions
