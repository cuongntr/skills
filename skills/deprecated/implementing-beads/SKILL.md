---
name: implementing-beads
description: "Implements beads by selecting the next actionable bead, executing the work, validating per the bead's DoD, and closing it. Works with both br/bv and bd tool ecosystems. Use when ready to start coding from an implementation-ready bead graph, or when told to implement/work on beads."
argument-hint: "Optional: specific bead ID, label filter, or 'next' for auto-selection"
metadata:
  internal: true
---

# Implementing Beads — AI-Driven Bead Execution

Picks the best bead(s) to work on, implements them (sequentially or in parallel via sub-agents), validates, closes, and moves to the next.

## Tools

This skill works with either `br`/`bv` (Rust/SQLite ecosystem) or `bd` (Go/Dolt ecosystem). Detect which to use:

1. Run `which br` and `which bd` to check availability
2. If both exist, check the project's `.beads/` directory:
   - `.beads/embeddeddolt/` or `.beads/dolt/` exists → **bd** project
   - `.beads/beads.db` or `.beads/issues.jsonl` exists → **br** project
   - Neither → new project; use whichever is available
3. Use the detected tool for all bead operations below

**Command compatibility:** `br` and `bd` have similar core workflows, but flags and advanced subcommands can differ by version. Verify supported syntax with `<tool> help <command>` before claiming, graph rewiring, or other advanced operations.

### bv → bd Command Mapping

The `br` ecosystem uses the companion `bv` viewer for agent-oriented triage. The `bd` ecosystem has equivalents built in. **Warning:** never run bare `bv` — it launches an interactive TUI and blocks.

| bv command (br ecosystem) | bd equivalent | Notes |
|---|---|---|
| `bv --robot-triage-by-track` | `bd ready --json` + inspect deps | bd has no depth grouping; check dependency edges manually for parallelism |
| `bv --robot-next` | `bd ready --json` | Selection only; claim separately using syntax confirmed by installed-tool help |
| `bv --robot-triage` | `bd ready --json` | Returns all unblocked beads |
| `bv --robot-plan` | `bd graph <root-id> --json` | Dependency visualization |
| `bv --robot-impact "files"` | *(no equivalent)* | Manually check bead descriptions for file overlap |
| `bv --robot-triage --robot-by-label <l>` | `bd ready -l <label> --json` | Label-filtered ready list |
| `br robot-docs` | `bd prime` | Agent workflow context / SSOT |

**Claiming work:** Selection does not imply ownership. Check `<tool> help update` and project conventions, then claim or mark `in_progress` only with syntax supported by the installed version.

## Execution Mode Selection

Before starting, assess whether beads can be parallelized:

```bash
# Get actionable beads at current dependency depth
bv --robot-triage-by-track
```

This returns beads grouped by **topological depth** — track-A = all items actionable now (depth 0), track-B = items that become actionable after track-A clears, etc. Multiple items in track-A can run in parallel.

### Decision: Serial vs Parallel

**Use serial mode** (default) when:
- Only 1 actionable bead at a time
- All actionable beads touch overlapping files
- The project is small or changes are tightly coupled

**Use parallel mode** when ALL of these are true:
- Track-A has 2+ actionable beads
- File conflict check passes (see below)
- Each bead is truly self-contained

### File Conflict Check (required before parallel)

Before spawning parallel sub-agents, verify beads don't touch the same files:

```bash
# For each candidate bead, check file impact (comma-separated paths)
bv --robot-impact "src/api/auth.ts,src/api/middleware.ts"
bv --robot-impact "src/api/routes.ts,src/api/handlers.ts"
```

If `--robot-impact` shows overlap between two beads → those beads MUST be serialized, not parallelized.

## Parallel Execution

When parallel mode is appropriate:

1. Select actionable beads from track-A (same dependency depth, safe to parallelize)
2. Verify no file overlap between selected beads
3. **Spawn a sub-agent for each bead** — each sub-agent receives:
   - The full bead content (`br show <bead-id>`)
   - The implementation rules from this skill (steps 1–5 below)
   - Instruction to report results but NOT close the bead yet
4. **Wait for all sub-agents to complete**
5. **Review results sequentially** — check for unexpected conflicts between parallel changes
6. If clean → close all completed beads, then reassess tracks for next parallel batch
7. If conflicts → resolve conflicts, then close beads one by one

### Parallel Safety Rules

- **Max parallel beads** = number of actionable beads in track-A (never force parallelism across dependency depths)
- **Each sub-agent works in isolation** — it only knows about its own bead
- **Sub-agents do NOT close beads** — the main agent reviews and closes after all sub-agents finish
- **If any sub-agent fails or reports issues** — pause parallel execution, resolve, then continue
- **When in doubt, serialize** — incorrect parallel execution is worse than slow serial execution

## Bead Selection (Serial Mode)

```bash
# Auto-select the single best bead to work on now
bv --robot-next

# Full triage with multiple recommendations
bv --robot-triage

# Execution plan respecting dependency order
bv --robot-plan

# Filter by label
bv --robot-triage --robot-by-label <label>
```

If the user specifies a bead ID, skip selection and work on that bead directly.

## Preflight: GO / SPLIT / BLOCK

Before starting implementation, run this preflight protocol to determine whether the bead is ready to implement, needs splitting, or should be blocked:

### Restate Outcome / Proof / Revert
- **Outcome:** State the single verifiable outcome this bead produces in one sentence.
- **Proof:** State the cohesive validation bundle that proves the outcome (tests, logs, API response, visual evidence).
- **Revert:** State the project-approved rollback or disable path. Do not assume commits, stashes, migration rollback, or feature flags are available.

### Inspect Actual Code
Read the files the bead touches. Do not rely on the bead description alone — the actual code may reveal complexity, existing patterns, or hidden dependencies not captured in the bead.

### Re-run Execution Atom / Hard Split Triggers
Apply the Execution Atom criteria (see below) to this bead. If a **decomposition-only** split trigger fires while scope/design are settled, go to the Safe Split-on-Discovery Protocol. If product, architecture, auth-policy, or design remains unresolved, return **BLOCK** instead of manufacturing a split.

### Confirm Dependencies, Environment, and WIP Ownership
- **Dependency-ready vs implementation-ready:** A bead may be dependency-ready (all blocking beads closed, CLI shows `ready`) but not implementation-ready (code context unclear, design decisions pending, environment not set up). Distinguish these at preflight. Do not add a persisted readiness label — this is a runtime assessment only.
- **Environment:** Confirm required services, credentials, and tooling are available.
- **WIP ownership:** Ensure no other agent or person has an active claim on the files this bead touches. If overlapping WIP exists, coordinate before proceeding.

### Decision
- **GO** — bead passes all checks, proceed to implementation.
- **SPLIT** — decomposition-only trigger fires while outcome and design are already settled; apply Safe Split-on-Discovery Protocol.
- **BLOCK** — critical blocker (missing dep, environment/ownership issue, or unresolved product/architecture/auth-policy/design decision), return to the owning artifact or surface to the user. Create a discovery/decision child only when discovery is already an explicitly authorized plan outcome.

## Implementation Steps (per bead)

For each bead (whether executed directly or by a sub-agent):

### 1. Read the Bead
```bash
br show <bead-id>
```
Read the full bead: objective, scope, constraints, dependencies, validation/DoD. The bead is your **sole specification** — do not look for a separate plan document.

### 2. Pre-Flight Check (light)
- Run the full **Preflight: GO / SPLIT / BLOCK** protocol (see above) before proceeding.
- If the preflight returned **GO**, proceed. If **SPLIT**, follow the Safe Split-on-Discovery Protocol. If **BLOCK**, surface to the user.
- Distinguish **dependency-ready** (CLI shows `ready`, blocking beads closed) from **implementation-ready** (code context clear, design decisions resolved, environment ready). Both must be true before starting.

### 3. Execution Atom

Each bead must be an **Execution Atom** — the smallest unit worth implementing independently:

| Criterion | Meaning |
|---|---|
| **One outcome** | One observable postcondition; supporting tests/docs may stay with it |
| **Primary change mode** | One dominant transition such as contract, schema, implementation, adoption, cutover, cleanup, rollout, or discovery |
| **Attributable validation** | A cohesive validation bundle whose failures can be attributed to this outcome |
| **Controlled checkpoint** | The outcome has a project-approved revert, disable, or containment path; irreversible work names its irreversible point and owning R3 decision/evidence |
| **Known-enough** | No unresolved decision can materially change the implementation approach |

#### Hard Split Triggers

Stop and split when the bead combines independently reviewable outcomes such as:

- **Provider + consumer** — defining/implementing a contract and adopting it in a separate consumer
- **Schema + backfill / cutover / cleanup** — persistent-state phases with distinct failure and rollback profiles
- **Authorized discovery + implementation** — split only when the plan explicitly authorizes discovery as an outcome; otherwise unresolved product/architecture/auth-policy/design is BLOCK and returns upstream
- **Implementation + rollout** — code delivery and production activation have different lifecycle or evidence
- **Compatibility seam + migration + cleanup** — introduce, adopt, and remove are separate checkpoints
- **Independent validation domains** — only when validation needs a distinct environment, timing window, owner, or rollback lifecycle; ordinary unit/integration evidence for the same outcome stays together
- **Cross-repo code** — changes cannot be implemented and validated safely in the same workspace/pass
- **Independent checkpoints** — two parts can be merged, reviewed, or reverted separately and each has its own `Done when`

If proposed children cannot be merged or reverted independently, do **not** force a split. Keep the coherent outcome together or introduce a compatibility seam that creates safe checkpoints first.

Do not use complexity scores, file counts, or line counts as hard limits. Time is a warning only: work expected to take many focused hours or a full day requires a split review, but remains one bead when it is one coherent outcome. For long atoms, record incremental validation and a precise WIP/resume note before interruptions; do not manufacture child beads merely to make elapsed time look smaller.

#### Within an Atom
- **Stay in scope** — only do what the atom describes; note unrelated work instead of fixing it
- **Follow conventions** — read neighboring code first and reuse project patterns
- **Work incrementally** — keep changes reviewable and verify along the way
- **Non-goals are hard boundaries**
- **Checkpoint according to user/project Git policy.** Never commit or stash unless authorized; use an isolated worktree, patch, or explicit WIP note when that is safer.

### 4. Validate (with Risk-Based Review)

Execute the validation defined in the bead's Definition of Done. The depth of review depends on the risk level (see **Review by Risk** section):

- Run specified tests (unit, integration, e2e as defined)
- Run type-checking if applicable
- Perform manual verification steps if described
- Ensure no regressions in related functionality
- Collect validation evidence (test output, screenshots, logs) to include in the close reason

### 5. Close the Bead
```bash
br close <bead-id> --reason "Implemented: <brief summary>; validated: <evidence>" --suggest-next
```
Verify the exact close flags with `<tool> help close`. Record concise validation evidence in the close reason or the project's supported comment/evidence field.

Risk-based review is a default recommendation, not a universal governance gate. Satisfy any review or approval explicitly required by the bead, plan, user, or repository policy before closing.

### 6. Report & Continue
After closing, provide a brief summary:
- What was changed (files, key logic)
- Validation results
- Any issues discovered outside this bead's scope (note them, don't fix them)
- What `--suggest-next` returned as the next candidate

Then pick the next bead and repeat.

## Safe Split-on-Discovery Protocol

When a preflight or in-implementation discovery reveals that a bead should be split, follow this protocol:

### Freeze and Document WIP
1. Stop expanding the current change.
2. Record modified files, completed work, validation run, and remaining work.
3. Preserve WIP without touching unrelated user changes. Use an authorized commit, isolated worktree, patch, or explicit WIP note; never stash or commit by default.

### Create Atomic Children and Snapshot the Graph
1. Snapshot the original bead's prerequisites, downstream dependents, hierarchy, status, and ownership.
2. Create self-contained children under the original coordinator when the tool supports parent links; preserve the original source profile (`implementation-plan#WP`, `quick-brief#Tn`, or incident tracking), copy `Requirements`/`Design refs`, and add `Split-from: <original-id>`.
3. Rewrite the original as a scope-free coordinator/join and identify root and terminal children.
4. Using installed-tool help and project conventions, release/reset the original claim and move it out of active implementation so resume logic cannot select it as WIP. If that transition cannot be performed safely, stop before claiming a child.

### Dependency Wiring
- Every root child inherits each prerequisite of the original that is required to start safely.
- For a sequence `C1 → C2 → C3`, encode `C2 depends on C1`, then `C3 depends on C2`.
- The original becomes a coordinator/join and depends on every terminal child; it contains no new implementation scope.
- Downstream beads continue to depend on the original coordinator.
- For parallel branches, the coordinator depends on every branch terminal.
- Verify the impacted graph for cycles, missing prerequisites, and plausible dependency-ready beads before resuming.
- After every terminal child closes, verify their evidence and close the coordinator with a join summary using supported commands. Do not send the coordinator through implementation preflight; downstream work stays blocked until this close transition completes.

### WIP Assignment Rules
- Assign coherent, validated WIP to one child only.
- Do not parallelize overlapping or dirty WIP; isolate ownership first.
- If WIP mixes multiple children and is not green, preserve it only as a reference patch/note and restore a safe starting state without discarding user work.
- Scope/design change requires a plan delta; decomposition-only split does not.

### Resume
After confirming the original coordinator is no longer active/claimed, claim the first **dependency-ready root child** using supported project conventions, then run the standard preflight.

## When to Stop

- All beads in scope are closed
- A blocking issue is discovered that requires plan revision
- The user asks to stop
- A bead's prerequisites are not actually met despite being marked as closed

## Claim / Resume

### Prioritize In-Progress Beads
When selecting a bead to work on, prioritize beads already in `in_progress` state within the current feature scope. Resuming existing work is more efficient than starting new work.

### Claim Before Edit
If the selected ecosystem supports claiming, claim the bead before editing. Verify support first:

```bash
br help update
bd help update
```

Do not assume identical claim flags. Use only syntax shown by the installed tool version; if atomic claim is unavailable, follow the project's coordination convention and record ownership without inventing a command.

### Resume Flow
1. List beads in `in_progress` state within the feature scope
2. Select the most advanced one (closest to completion)
3. Read its current state and any WIP notes
4. Claim it (if not already claimed) and continue implementation

## Important Rules

- **One bead at a time per agent.** Each agent (main or sub-agent) works on exactly one bead. Finish and close before starting the next.
- **Never modify code outside the bead's scope.** If you notice a bug elsewhere, note it as a comment on the relevant bead or create a new bead.
- **If a bead is unclear**, read it carefully again. If still unclear after re-reading, ask the user rather than guessing.
- **If implementation reveals the bead was wrong** (missing context, bad assumption), stop and surface the issue rather than working around it silently.
- **Parallel ≠ faster if unsafe.** Only parallelize when file conflict check passes. One bad merge costs more time than serial execution saves.

## Review by Risk

Apply risk-based review depth in both serial and parallel execution. The risk level is determined by the bead's impact area and the nature of the change.

### Risk Levels

| Level | Typical signals | Default review depth |
|---|---|---|
| **R0** | Docs, comments, mechanical behavior-preserving change | Self-review + targeted validation |
| **R1** | Isolated behavior/internal integration | Standard diff review + relevant tests |
| **R2** | Public API, additive data change, auth enforcement, concurrency, critical path | Recommend independent diff review and stronger integration/negative evidence |
| **R3** | Destructive data change, privilege expansion, breaking contract, multi-service cutover, weak rollback | Escalate review/approval and rehearsal according to project/user governance |

### Applying the Table
- The bead, plan, repository policy, and user instructions are authoritative; the table supplies defaults where they are silent.
- Rehearsal is not a universal gate. Every R3 item must record an accountable risk owner, rehearsal selected or declined, rationale, and alternative containment/evidence when declined. Block on rehearsal evidence only when governance or that decision requires it; block the change when no accountable decision or credible containment exists.
- In serial mode, apply the appropriate review before close when available or required.
- In parallel mode, the main agent always reviews combined results for interactions; raise review depth for R2/R3 rather than hard-blocking unrelated low-risk beads.
- Never claim human approval, staging verification, or rehearsal happened without evidence. If governance requires evidence that is unavailable, stop and report the blocker.

### Close Reason / Report
Record:
1. What was done.
2. Concrete validation evidence.
3. Risk level and review actually performed, when relevant.
4. Open items outside scope.
5. Commit/PR reference only when one exists and project/user policy permits it.
