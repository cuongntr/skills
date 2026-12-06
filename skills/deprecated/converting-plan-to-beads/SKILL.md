---
name: converting-plan-to-beads
description: "Converts an execution plan into a Beads task graph using the br or bd CLI. Creates hierarchical, dependency-aware bead structure where each leaf bead is self-contained for AI implementation. Use after plan is reviewed and ready for bead conversion."
argument-hint: "Path to the execution plan, or additional scope hints"
metadata:
  internal: true
---

# Converting Plan to Beads — Task Graph Generation

Converts a reviewed execution plan into a complete Beads task graph using `br` or `bd`.

## Critical Design Constraint

**The implementing AI will NOT see the execution plan.** Every implementable leaf bead must be independently actionable from its own title, description, and dependency edges alone. If a bead is unclear without reading the plan, the conversion has failed.

## Decomposition vs Transcription

This skill converts a plan into a bead graph through **decomposition**, not transcription. Transcription copies plan items 1:1 into beads. Decomposition analyzes each work package, identifies its atomic execution units, and maps them 1:N when needed — splitting only for atomicity, never to invent behavior, design, or scope.

**The plan is scope authority.** Every bead must trace to a plan requirement. If a plan item is already atomic, keep it as one bead. If it bundles multiple independent outcomes, split it. If it is too vague to decompose, surface the gap — do not guess.

## Tool Detection

This skill works with either `br` (Rust/SQLite) or `bd` (Go/Dolt). Detect which to use:

1. Run `which br` and `which bd` to check availability
2. If both exist, check the project's `.beads/` directory:
   - `.beads/embeddeddolt/` or `.beads/dolt/` exists → **bd** project
   - `.beads/beads.db` or `.beads/issues.jsonl` exists → **br** project
   - Neither → new project; use whichever is available (prefer `bd` if both installed)
3. Use the detected tool for all bead operations below

`br` and `bd` share similar core commands (`create`, `show`, `update`, `close`, `list`, `dep`, `lint`, `ready`, `graph`). Verify exact flags with `<tool> help <command>` when using advanced features like parent linking, graph import, or dependency commands.

## Bead Creation Strategy

Use a tool-specific creation path. For `bd`, prefer one-pass graph creation when the installed version supports it. For `br`, prefer a scripted loop of CLI `create` calls that captures generated IDs. In both cases, prepare the complete node/dependency map first, add dependency edges explicitly afterward, and verify the resulting graph.

**Always verify the exact flags/schema with `<tool> help create` first** — the formats below were observed at time of writing and may shift between tool versions.

### bd — `bd create --graph <file.json>`

JSON schema (note: top-level key is `nodes`, per-node key is `key`, not `id`):

```json
{
  "nodes": [
    {"key": "p", "title": "Parent workstream", "type": "epic", "description": "..."},
    {"key": "a", "title": "Implement X", "type": "task", "description": "...", "parent": "p"},
    {"key": "b", "title": "Validate X", "type": "task", "description": "...", "parent": "p"}
  ]
}
```

`key` is a local alias used only inside the file; bd maps each to a real generated ID and prints the mapping. `parent` links create the hierarchy in the same pass.

**Critical gotcha:** a `deps` field inside the graph JSON may be silently ignored (it was in testing — only `parent` links were created). **Do not rely on it.** Add every dependency edge explicitly after creation with `bd dep add <dependent> <prerequisite>`, then verify (see Validation Gate).

### br — scripted CLI creation

`br` has no `--graph`. Its `-f` markdown import is fragile, so prefer a scripted loop of `br create ... --silent` calls that captures each printed ID. Only use `br sync --import-only` when the project already relies on JSONL import and the installed `br help sync` plus current schema have been verified; do not append directly to `.beads/issues.jsonl` as the default workflow. Add dependency edges through the CLI after creation.

The intended dependency meaning is `<issue> depends on <prerequisite>`. Confirm the installed syntax with `<tool> help dep` before adding edges.

## Preflight

Before creating any beads:

1. Detect the correct CLI tool (see above).
2. If `.beads/` exists, run `<tool> list` to understand the current graph state.
3. Determine whether you are **creating a new graph** or **extending an existing one**.
4. If extending: reuse or link existing beads rather than duplicating. If intent is unclear, ask.
5. Verify the plan has enough implementation detail to produce self-contained leaf beads. If you cannot write concrete objectives, components, or validation without inventing information, **stop and ask for clarification** rather than guessing.
6. If the plan uses the `feature-workflow` contract, require both `Status: Active` and dated `Plan-ready: PASS — <date> — <owner>` evidence. A Draft plan or Active plan without evidence returns to `plan-ready-for-beads`; do not infer PASS from status or prose quality.

## Conversion Workflow

1. **Read the plan fully** before creating any beads.
2. **Plan is scope authority.** Do not reinterpret the project if the plan already resolves intent, scope, sequencing, and rationale.
3. **Read repo/workspace context** to map the plan to actual files, modules, and constraints. If repo context contradicts the plan materially, do not silently change scope — record the discrepancy as an explicit assumption and surface it.
4. **Build a trace map** — for each major plan section/requirement, note which bead(s) will cover it. This ensures nothing is silently dropped.
5. **Draft the hierarchy** — create top-level parent beads for major workstreams, then child beads underneath.
6. **Write leaf bead descriptions** using the template in `reference/leaf-bead-checklist.md`. Include provenance (`Source` reference to the originating plan item) and ensure each bead satisfies the Execution Atom criteria. Put required checklist content in the bead description, not comments.
7. **Identify dependency edges** — see Dependency Rules below.
8. **Prepare the creation map** — author nodes with aliases, titles, descriptions, types, parent links, intended dependencies, and caller/project-required labels. In feature workflow, apply `feature:<name>` to every node plus applicable `service:*`, `change:*`, and `stack:*` labels.
9. **Create with the detected tool's supported path** — `bd` graph import when verified, or a scripted `br create` loop — and capture alias → generated-ID mappings. If creation cannot set labels, apply them afterward using help-verified update syntax.
10. **Add dependency edges explicitly** with `<tool> dep add` using the generated IDs — never assume the batch file's `deps` field created them.
11. **Validate the graph** — see Validation Gate below.

## Execution Atom

`reference/leaf-bead-checklist.md` is the canonical leaf contract: required fields, conditional risk context, all five Execution Atom invariants, and hard split triggers. Read it before drafting the graph. If a candidate fails, split it, enrich it from authoritative sources, or surface the unresolved decision; never compensate by inventing design.

## Decomposition Rules

### Core Principle

**Map plan items to beads through decomposition, not transcription.** A plan item may map to one bead (if already atomic) or multiple beads (if it bundles independent outcomes). Never split to invent behavior, design, or scope — the plan is scope authority.

### Hierarchy

1. Create a clear top-level hierarchy based on the plan's major workstreams. Prefer 2–3 levels of depth unless the plan is unusually large. Avoid parent beads with only one child unless it genuinely improves clarity.
2. Under each top-level bead, create tasks reflecting: enabling work, implementation, integration, validation, rollout/hardening as relevant.
3. Use imperative, deliverable-focused titles: ✅ "Add reversible migration for user session expiry" — ❌ "Database changes."

### Split decision

Apply the canonical triggers in `reference/leaf-bead-checklist.md`. The plan may identify non-obvious safety boundaries, but it must not pre-author every child. The converter owns the exact split. When no trigger fires, keep one coherent bead even if it touches many files.

### What Not to Split

- **Do not split by layer or file mechanically.** A single Execution Atom may touch controller, service, and repository if the change is one coherent outcome (e.g., add one API endpoint).
- **Tests stay with the same outcome in the same bead** unless they require distinct environment setup or produce different evidence types (e.g., unit tests inline, E2E tests in a separate bead because they need a staging environment).
- **Do not create beads for mechanical steps** that are naturally part of one implementation pass (e.g., "install dependency" is not a bead; "add the dependency and implement the feature" is).

### Time as Warning, Not Gate

Time estimates are a warning mechanism, not a split criterion:

- If a bead is expected to take **many hours or longer** of focused work, review for split triggers, but keep it whole when it remains one safe outcome. Long-running implementation or validation alone is not a split reason.
- If a bead is expected to take **minutes**, consider whether it is too trivial to be a separate bead — merge it into a related bead unless it has an independent validation/rollback path.
- Do not use complexity scores, file counts, or line-count limits as split criteria. An Execution Atom may legitimately touch many files (e.g., a rename across a codebase) or be a single-line change (e.g., a config toggle).

### Decomposition Patterns

These are proven patterns for common plan structures. Use them as templates, not rigid rules.

#### Migration
- Bead 1: Schema change (add columns, new table) — reversible
- Bead 2: Backfill script + verification
- Bead 3: Cutover logic (dual-write, read-old-fallback)
- Bead 4: Cleanup (drop old columns, remove fallback paths)
- *Do not merge unless the entire migration is one atomic deploy step.*

#### API Contract
- Keep contract definition, server implementation, and ordinary contract validation together when they form one provider checkpoint.
- Split a contract bead only when the contract is independently reviewed/published or has a distinct lifecycle/evidence boundary.
- Split consumer adoption when ownership, repository, deployment, or rollback lifecycle differs.

#### Auth / Policy
- Bead 1: Auth infrastructure (middleware, token validation, policy engine)
- Bead 2: Per-feature auth integration (guards, role checks, policy wiring)
- *Split only when the auth mechanism itself is a distinct deliverable from wiring it into features.*

#### Refactor
- Bead 1: Introduce compatibility seam (extract interface, add adapter, deprecate old path)
- Bead 2: Migrate each caller (one bead per caller or caller group if independent)
- Bead 3: Remove old path + cleanup
- *Do not merge callers that have different validation needs or rollback profiles.*

#### Cross-Stack
- Bead 1: Backend changes (API, data, logic)
- Bead 2: Frontend changes (UI, client logic)
- Bead 3: Integration test / E2E validation
- *Only split if each stack change is independently verifiable and deployable.*

#### Validation / Rollout
- Bead 1: Implementation
- Bead 2: Staged rollout (feature flag, canary, migration orchestration)
- Bead 3: Validation / monitoring (dashboards, alerts, smoke tests)
- *Keep validation with implementation unless it requires distinct infrastructure or timing.*

## Dependency Rules

Represent two different relationships clearly:

- **Hierarchy** (parent/child): grouping and workstream structure.
- **Dependencies**: execution prerequisites where one deliverable must exist before another starts.

Do not add an edge merely because a bead is a child of another bead.

**Lift coarse work-package dependencies deliberately:**
- If `WP-B depends on WP-A`, root beads of B depend on the relevant terminal producer beads of A.
- If all of A must finish, make every B root depend directly on every terminal leaf of A. Avoid an open coordinator barrier unless the workflow explicitly defines how and when that coordinator is closed.
- If only one producer output is required, narrow the edge to that terminal bead and record why; do not block unrelated parallel work.

**Common prerequisite edges:**
- Schema/API/interface changes → before consumers
- Shared infrastructure → before features that use it
- Migrations → before code relying on migrated data
- Test harnesses/fixtures → before test-heavy work
- Rollout/hardening → after implementation and integration
- Operational documentation → after behavior is finalized

Add dependencies only when an output is required to start or safely complete another bead.

## Leaf Bead Content

Every implementable leaf bead MUST include the items from `reference/leaf-bead-checklist.md`. Read it before creating beads.

**Key principles:**
- Duplicate facts and constraints from the plan into beads where they affect implementation — but compress them. Do not copy full prose paragraphs.
- Any assumption that affects implementation must appear in the relevant leaf bead descriptions, not only in the final response summary.
- **Provenance:** Every leaf uses canonical `Source`, `Requirements`, and `Design refs` fields from the checklist. `Split-from` is used only when an existing bead is split after creation. These are references, not a live trace manifest or readiness label.

## Non-Leaf (Parent/Group) Beads

- Include purpose and scope summary
- Do not need the full leaf-bead checklist
- Should make the graph structure legible at a glance

## Validation Gate

After creating the graph, validate before reporting completion:

1. Check installed help and run the supported integrity command (`br lint`, `bd doctor`, or another verified equivalent); fix structural issues.
2. **Full structural/dependency verification:** use graph/dep commands to confirm every intended edge and hierarchy link exists, no cycle/false-ready node exists, and initially-ready leaves are plausible. This catches silently ignored batch `deps`; re-add missing edges and re-run the affected checks without sampling.
3. **Full leaf contract audit:** review every implementable leaf against `reference/leaf-bead-checklist.md`, including provenance and all five Execution Atom criteria. Report exceptions only, but do not sample readiness; spot-check 2–3 descriptions afterward only for writing quality.
4. **Label check:** using installed-tool-supported list/show output, verify every created node has caller/project-required labels (`feature:*` in feature workflow; applicable `service:*`, `change:*`, `stack:*`).
5. Fix all issues before summarizing.

**A completed graph is valid when:**
- Every major plan requirement maps to at least one bead
- Every leaf satisfies the complete leaf checklist and all five Execution Atom criteria
- Every leaf has canonical provenance fields, using `N/A` where appropriate
- Work-package sequencing is lifted into correct leaf prerequisites
- Required feature/service/change/stack labels are present
- Initially dependency-ready beads are plausible starting points

## Do Not

- Rewrite the plan into a flat checklist
- Omit dependency edges that materially affect execution
- Confuse hierarchy (grouping) with dependencies (execution order)
- Collapse risky integration work into vague beads
- Create beads that merely repeat section titles without execution value
- Create leaf beads ambiguous to an AI implementer working without the plan
- Invent scope, constraints, or sequencing not in the plan — surface gaps instead
- Drift from the plan without a strong reason

## After Completing

Provide a concise summary of:
- Top-level beads created (with IDs)
- Most important dependency chains
- Discrepancies between plan and repo context (if any)
- Assumptions carried forward from the plan
- Leaf beads that may need extra polish (handoff to `polishing-beads`)
