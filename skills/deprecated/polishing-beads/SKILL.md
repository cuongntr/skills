---
name: polishing-beads
description: "Structural/targeted readiness audit for bead graphs. Audits leaves for structural sizing and dependency correctness; subsequent passes only touch changed beads or frontier. Use when conversion detects exceptions, graph is legacy/un-audited, beads or frontier have changed, or user explicitly requests a readiness audit."
argument-hint: "Optional: converter exceptions, changed beads/frontier, legacy scope, or explicit full scope (default: trigger-selected impacted scope; full only without a trustworthy baseline)"
metadata:
  internal: true
---

# Polishing Beads — Structural/Targeted Readiness Audit

**Contract: MODIFIES BEADS.** This skill audits the bead graph and fixes issues to ensure every leaf bead is ready for AI implementation. It is a structural/targeted audit, not a quota-based multi-pass polish.

## Trigger Conditions

Run this skill when any of the following is true:

- **Conversion exceptions** — the converter flagged beads with structural issues, missing deps, or oversized scope
- **Legacy / un-audited graph** — the bead graph was created before this audit process existed, or was imported from another system
- **Bead or frontier changed** — beads have been added, removed, split, merged, or reordered since the last audit
- **User requests** — the user explicitly asks for a readiness audit or polish pass

Do NOT run this skill preemptively on a freshly converted, already-audited graph with no changes.

## Critical Principle

The implementing AI will only see individual beads, not the execution plan. Every leaf bead must be a self-contained implementation brief.

## Tools

This skill works with either `br` (Rust/SQLite) or `bd` (Go/Dolt). Detect which to use:

1. Run `which br` and `which bd` to check availability
2. If both exist, check the project's `.beads/` directory:
   - `.beads/embeddeddolt/` or `.beads/dolt/` exists → **bd** project
   - `.beads/beads.db` or `.beads/issues.jsonl` exists → **br** project
   - Neither → new project; use whichever is available
3. Use the detected tool for all bead operations below

**Command compatibility:** `br` and `bd` have similar core workflows, but flags and advanced subcommands vary by version. Verify exact syntax with `<tool> help <command>` before graph rewiring or other advanced operations.

**Inspecting the graph:** With `br`, use `bv --robot-graph` or `bv --robot-insights` for graph health analysis (never bare `bv` — it launches a blocking TUI). With `bd`, use `bd list --json`, `bd ready --json`, `bd graph`, and `bd doctor`.

## Audit Procedure

### Choose audit scope before pass 1

| Trigger | Initial audit scope |
|---|---|
| Converter exceptions | Flagged leaves plus the relevant transitive prerequisite/dependent closure |
| Reliable changed bead/frontier set | Changed leaves plus the relevant transitive prerequisite/dependent closure |
| Legacy/un-audited graph, explicit full request, or no trustworthy baseline | 100% of non-closed leaves in the requested feature/scope |

Audit every non-closed implementable leaf **inside the selected scope** against `reference/readiness-checklist.md`; do not sample that scope. Inspect closed leaves only for dependency/provenance context; do not rewrite or structurally split historical closed work. This is a delta/exception audit after a successful conversion, not an unconditional repeat of the converter's full audit.

Content/readiness review is scoped as above, but **structural integrity has a graph-wide floor on every pass**: run the installed-tool-supported integrity/cycle check and verify that changed edges do not create cycles or false-ready nodes anywhere in the feature graph. Narrow the transitive closure only when the edge effect is provably local.

Focus areas:
- **Structural sizing** — is each leaf appropriately sized? Oversized beads must be split (see Structural Split below).
- **Dependency correctness** — verify every intended dependency edge actually exists in the graph. Run `<tool> dep tree <id>` (or `bv --robot-graph` / `bd graph`) and `<tool> ready`. Edges can be silently lost at creation time (the graph-JSON `deps` field may be ignored), leaving beads that *look* sequenced but are not. If a bead that should be blocked appears in `ready`, its edge is missing — re-add it with `<tool> dep add <dependent> <prerequisite>`.
- **Self-containedness** — can an AI implementer complete this bead without reading the original plan?
- **Concrete output** — does the bead specify a concrete deliverable?
- **Scope clarity** — is in-scope vs out-of-scope explicit?
- **Validation / DoD** — does each leaf define how success is verified?

### Subsequent Passes: Changed Beads / Frontier Only

The caller should provide changed bead IDs or the impacted frontier. Audit their relevant transitive prerequisite/dependent closure. If no trustworthy baseline or change set is available, fall back to a full audit of the requested scope rather than guessing which beads changed.

Do not re-audit known-unchanged beads when a reliable change set exists.

## Execution Atom assessment

`reference/readiness-checklist.md` owns this skill's atom/readiness criteria. Apply all five invariants and its split tests to every leaf in the selected scope. The stage-specific response is: repair missing context/edges, structurally split independently reviewable outcomes, or return unresolved scope/design to the plan owner. Never split by duration, line/file count, code layer, or supporting tests/docs alone.

## Structural Split (Mandatory for Oversized Beads)

When a **non-closed** bead is oversized (multiple independently reviewable outcomes), structural split is mandatory. Never add children or new blockers beneath an already-closed bead: if remaining risk needs work, create an approved follow-up/remediation bead with correct dependencies. If downstream work has already started and rewiring could invalidate it, stop and surface the conflict instead of mutating the graph.

### Safe Graph Split Procedure

1. **Snapshot graph and state** — record prerequisites, downstream dependents, hierarchy, status, and ownership.
2. **Create atomic children** — parent them under the original when supported; copy canonical provenance; add `Split-from: <original-id>`; identify root and terminal children.
3. **Rewrite and release the original** — make it a scope-free coordinator/join and, using installed-tool help/project conventions, release/reset any active claim so it cannot be selected as implementation WIP. Stop if this cannot be done safely.
4. **Inherit prerequisites** — every root child receives each original prerequisite required for safe start.
5. **Wire internal order forward** — for `C1 → C2 → C3`, encode `C2 depends on C1`, then `C3 depends on C2`.
6. **Join safely** — downstream beads keep depending on the original; the original depends on every terminal child. After terminals close, verify their evidence and close the coordinator with a join summary; never run it as an implementation leaf.
7. **Verify the impacted frontier** — check cycles, actual edges, inherited prerequisites, state/ownership, and plausible dependency-ready results using commands confirmed by installed-tool help.

### Advanced CLI Commands

Before using any advanced command, verify its availability:

```bash
# br: check available subcommands
br --help
# bd: check available subcommands
bd --help
```

Common advanced commands (verify with `--help` before use):

```bash
# Verify graph integrity
br lint
bd doctor

# Inspect dependency tree
br dep tree <bead-id>
bd dep tree <bead-id>

# List ready beads
br ready
bd ready --json

# Graph visualization (text)
br graph
bd graph
```

## Scope Change Rules

- **Do NOT change approved scope.** Improving implementability within existing scope is always allowed.
- **Decomposition-only split is NOT a scope change.** Splitting a bead into smaller atomic children (following the Safe Graph Split Procedure) does not change scope — it refines granularity.
- **Design/scope change requires plan delta.** If the audit reveals that a bead's intended outcome requires a design change or scope expansion, do NOT implement it. Instead, return a plan delta describing the required change and stop.

## Readiness Verdict (No Persisted Labels)

Readiness is assessed at audit time and is not persisted as a label or score.

| Verdict | Definition | Determined By |
|---|---|---|
| **Dependency-ready** | Actual prerequisite edges are satisfied. | Graph inspection and installed-tool commands |
| **Implementation-ready** | The bead satisfies Execution Atom invariants and the readiness checklist. | Conversion validation, this audit, or implementer preflight |

A successful converter audit produces an implementation-ready graph by default. This skill re-establishes that verdict only for exceptions, legacy graphs, or changed beads/frontiers.

### Outcome-Based Stop Criteria

After each pass, determine whether to stop or continue:

| Outcome | Action |
|---|---|
| **No exceptions found** | Stop. Graph is ready for implementation. |
| **Only minor wording issues** | Fix in place, stop. No additional pass needed. |
| **Structural issues fixed** (splits, deps) | One more targeted pass on changed beads only, then stop. |
| **Design/scope gap detected** | Return plan delta, stop audit. Do not proceed. |
| **Material issues remain after fix** | One more pass on changed beads/frontier only. |

Do NOT run more than 2 passes without a clear reason. If issues persist beyond 2 passes, escalate to the plan author.

## Validation / Review by Risk

Structural atomicity and dependency checks apply to every audited bead. Increase content/evidence review depth according to risk:

| Risk | Examples | Default review depth |
|---|---|---|
| **High** | Auth, persistent data, public API, rollout/security-sensitive logic | Full context, edge cases, dependency and rollback evidence |
| **Medium** | Business logic, new feature, behavioral refactor | Standard checklist and relevant validation |
| **Low** | Rename, type fix, docs, trivial config | Concise content review, but still verify atomicity and dependencies |

Treat these as defaults; project/user governance decides mandatory approval.

## Operating Rules

1. Do NOT change approved scope — improve implementability within existing scope.
2. Do NOT add speculative features or over-engineer validation.
3. Do NOT persist readiness labels or complexity scores on any bead.
4. Preserve the graph's existing structure unless a structural change materially improves clarity (e.g., oversized beads must be split).
5. Match validation expectations to each bead's scope and risk — not every bead needs comprehensive tests.
6. Decomposition-only split is not a scope change; design/scope change requires a plan delta.

## Output Report

```markdown
# Bead Polish Report

## Scope Audited
- Which beads / frontier were inspected this pass

## Exceptions Found
- Only actual issues, not "all clear" entries
- Each exception: bead ID, issue type, fix applied

## Changes Made
- Most important improvements applied

## Graph and Readiness Verdict
- **Dependency integrity:** yes/no — intended edges exist, no false edges/cycles
- **Dependency-ready frontier:** bead IDs whose actual prerequisites are satisfied; list intentionally blocked beads separately when relevant
- **Implementation-ready:** yes/no for the audited non-closed scope — complete checklist, provenance, and Execution Atom invariants pass
- If not ready: what remains

## Stop Criteria Check
- Outcome: no exceptions / minor wording / structural fixed / design gap / material issues remain
- Recommend: proceed to implementation / one more targeted pass / escalate to plan author
```

## Related Skills

- `converting-plan-to-beads` — creates the bead graph that this skill audits
- `reviewing-plan` — reviews execution plans before bead conversion
- `implementing-beads` — implements beads after this audit passes them
