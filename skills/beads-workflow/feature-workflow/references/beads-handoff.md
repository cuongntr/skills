# Beads Handoff Protocol

The `feature-workflow` skill does **not** convert plans to beads itself, does **not** polish, does **not** implement beads. It **hands off** to three existing specialized skills:

| Skill | Role |
|---|---|
| `converting-plan-to-beads` | Reads the plan, produces a bead graph (hierarchy + dependencies + provenance) |
| `polishing-beads` | Audits beads to ensure the implementing AI has enough context (conditional/targeted) |
| `implementing-beads` | Picks a bead, implements, validates, closes |

This file defines the **handoff protocol** — what must be ready before invoking each skill, the expected output, and how to return to the main workflow when done.

## Core contract: 1:N work package → beads

A work package (WP-001, WP-002…) in the plan maps to **one or more beads**. The converter splits a WP into atomic beads — this is **legitimate decomposition**, not scope drift.

- **Canonical provenance:** every converted leaf carries `Source: <implementation-plan>#WP-...`, `Requirements: <REQ/AC IDs or N/A>`, and `Design refs: <links/sections or N/A>`. Manual/incident source profiles bypass this plan-to-converter handoff.
- **Coverage report:** derive it on demand by listing/searching bead descriptions with the installed tool or a one-shot repository script after checking supported commands. Do not invent a query flag or maintain a live manifest.
- **Dependency-ready vs implementation-ready:** CLI `ready` only means prerequisites are resolved. A successful converter audit produces implementation-ready leaves; targeted polish re-establishes that verdict for exceptions, legacy graphs, or changed beads.
- **No persisted readiness label:** implementation readiness is reassessed at conversion/audit/preflight time.

## Common preconditions for every handoff

- Beads ecosystem is ready at the project's location (read project context — `.beads/` may be at repo root, parent dir, or inside `planning/`).
  - Detect the tool: if `.beads/embeddeddolt` or `.beads/dolt` exists → use `bd`. If `.beads/beads.db` or `.beads/issues.jsonl` exists → use `br`.
  - The project's `AGENTS.md` usually states the tool clearly.
- You (the `feature-workflow` skill) are at the right phase. Do not invoke `converting-plan-to-beads` before the plan passes the `plan-ready-for-beads` gate.

## Handoff #1: Plan → Beads (invoke `converting-plan-to-beads`)

### Preconditions
- Plan at `docs/plans/<feature>-implementation-plan.md` has `Status: Active` **and** dated `Plan-ready: PASS — <date> — <owner>` evidence from `checklists/plan-ready-for-beads.md`; PASS freezes its phase scope. Active status alone is insufficient.
- The checklist is the authoritative converter-input contract. In particular, WPs are delivery slices with sources, outcomes, coarse prerequisites, and exit conditions; boundary hints are required only for non-obvious decomposition seams.

### How to invoke
Load the `converting-plan-to-beads` skill (per the harness's skill-loading mechanism — e.g. read its `SKILL.md` and follow its procedure). Provide:
- Plan path: `docs/plans/<feature>-implementation-plan.md`.
- `.beads/` path (per project context).
- Service prefix if multi-service: e.g. `iam:` so beads are labeled by service.
- Additional context: links to relevant requirement/design/ADR sources (so leaves can carry compressed execution context).

The `converting-plan-to-beads` skill will:
- Produce a bead graph with verified hierarchy and dependency edges.
- Produce canonical leaf provenance: `Source`, `Requirements`, and `Design refs`, using `N/A` where appropriate.
- Audit every implementable leaf for Execution Atom structure and implementation readiness.
- Run only commands supported by the installed `br`/`bd` version, verified with help when necessary.

### Decomposition-only split protocol
During initial conversion, a WP may map directly to multiple leaves; no `Split-from` field is needed because no prior bead existed. When an **existing** bead is split later:
1. Copy canonical `Source`, `Requirements`, and `Design refs` fields to every child.
2. Add `Split-from: <original-bead-id>` to every child.
3. Preserve original prerequisites on root children and keep downstream dependents behind an original coordinator/join.
4. Define the coordinator close transition: after all terminal children close, verify their evidence and close the scope-free coordinator before downstream work can start.
5. Record a concise split rationale.

A decomposition-only split does not change outcome or design. If decomposition requires new scope or a new design decision, fail the handoff and return to the plan/design workflow.

### Output
- Bead graph in the project's beads dir.
- Canonical provenance embedded in each implementable leaf (`Source`, `Requirements`, `Design refs`).

### After it's done
- Generate coverage on demand from canonical provenance using supported list/search/export capabilities; do not persist a live manifest.
- If conversion validation found no exceptions, implementation may proceed directly. Invoke Handoff #2 only for flagged exceptions, legacy graphs, changed frontiers, or explicit audit requests.

## Handoff #2: Polish Beads (invoke `polishing-beads`)

### Preconditions
- Bead graph exists (Handoff #1 done).
- You know the beads are **still open**, not yet implemented.

### How to invoke
Load the `polishing-beads` skill (per the harness's skill-loading mechanism). Provide:
- `.beads/` path.
- Context: which plan the feature being polished belongs to (so the skill can read the plan if needed).

The skill runs a conditional/targeted audit:
- Audit converter exceptions, legacy/un-audited graphs, or changed beads/frontiers.
- Skip a redundant pass when the converter's full validation succeeded and nothing changed.
- Fall back to a full requested-scope audit when no reliable changed set/baseline exists.

### Output
Verdict for the audited scope: dependency-ready and implementation-ready, with exceptions and fixes listed.

### When to stop polishing
- No material exceptions remain → move to Handoff #3.
- Missing scope/design context → return to the appropriate plan/design gate instead of repeating prose-only passes.

## Handoff #3: Implement (invoke `implementing-beads`)

### Preconditions
- Every selected bead passed the converter audit or a later targeted audit/preflight.
- Actual prerequisites are satisfied; CLI dependency-ready output alone is not proof of implementation readiness.
- Dev environment is ready per project instructions.

### How to invoke
Load the `implementing-beads` skill (per the harness's skill-loading mechanism). Provide:
- `.beads/` path.
- Mode: serial (default, safe) or parallel (only when file-conflict has been checked).
- Context: the feature "done" criteria (link `checklists/feature-done.md`).

The skill will:
- Select a bead using capabilities supported by the installed tool; claim it before edits when the installed version and project convention support claiming.
- Run GO/SPLIT/BLOCK preflight against actual code.
- Implement and validate.
- Apply risk-based review according to bead/plan/project/user governance.
- Close with validation evidence and suggest the next candidate when supported.

### Output
Each closed bead records implementation and validation evidence. Include commit/PR references only when they exist and policy permits them.

### When to stop implementing
- All beads in the feature are closed.
- The `feature-done` gate (`checklists/feature-done.md`) passes.

Then:
- Update the revision history of the PRD/design/plan.
- Archive the plan if its lifecycle is over (per the project's archive template if any).

## Handling "discovered work" during implementation

If, while implementing a bead, the AI discovers new work not in the plan:

- **Small + same approved scope**: create a `discovered` bead only when it refines an already-approved outcome and does not change design, sequencing contract, migration phase, auth policy, or public/consumed contract. Link the dependency and continue.
- **Medium + may affect the plan**: stop implementing, return to the `feature-workflow` skill, create a **delta-change** (`templates/change.md`). Re-run Handoff #1 for the delta.
- **Large / changes the PRD**: stop, escalate to the user, consider a new plan (see `PROCESS.md` § 4.3).

## When a handoff fails

| Symptom | Likely cause | Action |
|---|---|---|
| `converting-plan-to-beads` reports the plan lacks structure | The `plan-ready-for-beads` gate was skipped or evaluated loosely | Go back and augment the plan |
| `polishing-beads` still Needs-polish after targeted passes | Plan lacks context | Augment the plan, re-convert |
| `implementing-beads` finds a dependency-ready but non-atomic/unclear bead | Code reality exposed a decomposition or context gap | Run SPLIT for decomposition-only issues; return to plan/design for scope or decision gaps |
| `implementing-beads` reports a missing environment | Local setup not done | See the project's `AGENTS.md` § Environment Variables |

## Bead label / metadata convention

So that `feature-workflow` and the 3 bead skills cooperate well:

- Each bead has label `feature:<feature-name>` for easy filtering (`bv --robot-plan --label feature:<name>`).
- Each bead has a service label if obvious: `service:iam`, `service:billing`, … (service names per project convention).
- `discovered` beads have label `discovered`.
- Beads from a delta-change have label `change:<NNN>` (NNN matches `<feature>-change-NNN-...md`).
- Priority: P0/P1 only for hotfixes or true blockers; default P2.
- Cross-stack beads have label `stack:fe`, `stack:be`, or `stack:both`. Rationale + usage: see the project's cross-stack convention doc if any (e.g. `docs/engineering/cross-stack-workflow.md`).
  - `stack:both` is only used for pure coordination beads (e.g. "sync release notes"), not for code beads (code beads must be a single stack).
