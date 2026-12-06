# PROCESS — Feature Workflow (Reference)

This is the long-form reference for the `feature-workflow` skill. SKILL.md is the entry point and is sufficient for day-to-day work. This file explains **why** the process is designed this way, and is the lookup when the situation doesn't fit a standard variant.

Stack-agnostic skill: every tech-specific detail (build tool, migration tool, auth) is looked up via project context (see `references/project-context.md`); nothing is hard-coded in this document.

---

## 1. Philosophy

### 1.1 The problem to solve

Ad-hoc workflows — PRD → system design → MVP plan → ad-hoc specs → implement plan → repeat — typically have two problems:

- **Not rigorous**: missing clear gates between phases, leading to coding while changing the spec, or approved plans being edited silently.
- **No reuse**: each feature rewrites conventions, links the same ADR in different formats, or duplicates architectural descriptions because nobody knows they exist.

### 1.2 Two design principles

**Principle 1 — Tiers are separate.** Each artifact type belongs to exactly one tier; mixing tiers signals that scope is not understood. Practical consequences:

- PRD says **what + why + for whom**. Not schema, not code structure.
- Technical Design says **how**. Does not repeat personas or business motivation (link to PRD).
- Plan says **execution order**. Does not repeat design content.
- Bead says **unit of work**. It duplicates only the compressed context needed by an implementer who will not read the plan.

When you find yourself rewriting — stop and link.

**Principle 2 — Reusable beats per-feature.** Anything that repeats from the second feature onward, promote to a higher tier:

- Same architectural decision in two features → ADR.
- Same coding/test/db convention in two services → `docs/engineering/`.
- Same operational flow in two services → `docs/operations/`.

The `feature-workflow` skill enforces this by **requiring a scan for reusable assets before writing any new artifact** (see SKILL.md § "Scan for reusable context").

---

## 2. The 6-Tier Artifact Stack

Every artifact in the project belongs to one of 6 tiers:

| Tier | Name | Typical location | Nature | Reference template |
|---|---|---|---|---|
| 0 | Constitution / Conventions | `AGENTS.md`, `docs/engineering/` | Durable, rarely changes | — (project-defined) |
| 1 | Architecture | `docs/architecture/overview.md` | Durable, changes when ADR lands | — (extend existing) |
| 2 | Domain / API / ADR | `docs/adr/`, `docs/api/` | Durable, append-only | `docs/templates/adr.md` (if present) |
| 3 | Product Spec (PRD) | `docs/product/` | Per-feature, lives with the feature | `docs/templates/prd.md` (if present) |
| 4 | Technical Design | `docs/design/` | Per-feature or per-service | `docs/templates/technical-design.md` (if present) |
| 5 | Implementation Plan + Beads | `docs/plans/`, beads dir | Per-feature, ephemeral after done | — (plan: free-form; beads: br/bv/bd) |

**Rule**: Tiers 0-2 are **shared assets**. Tiers 3-5 are **per-feature**. When tiers 3-5 repeat across features → candidate to promote to tier 0-2.

**Note**: The folder layout above is common but not mandatory. Each project may place things differently (e.g. some projects merge `architecture/` into `design/`). Read project context for the actual layout.

---

## 3. 8-Step Lifecycle (detailed)

SKILL.md has the overview. This is the step-by-step detail with rationale and pitfalls.

### Step 1 — Intake
**Purpose**: Decide variant + detect duplication **before** spending effort on artifacts.

Ask the user (or infer from context):
- Which service/module is involved? New or running?
- Time pressure (hotfix)?
- User-visible change (if not → refactor variant)?
- Any existing ADR/PRD/design touching this area?

**Pitfall**: Skipping this step → duplication caught at phase 5 → forced rewrite. 10 minutes invested here saves hours later.

### Step 2 — PRD
**Purpose**: Document **what + why + for whom**.

Use the project's PRD template (if any) or this skill's fallback `templates/prd-minimal.md` (context, goals+metric, personas, journey, REQ+AC, NFR, boundary, roadmap, risks, open questions). Location: `docs/product/...` (adapt to project specifics).

PRD does NOT contain: concrete schemas, endpoint signatures, file structure, test strategy.

**Gate**: `checklists/prd-ready.md`. Pass the gate before moving to Technical Design.

**Common pitfalls**:
- Writing the PRD while coding → PRD becomes post-hoc justification, valueless.
- PRD contains specific technical solutions → locks design choices, leaves no design space.

### Step 3 — Technical Design
**Purpose**: Document **how**.

Use the project's Technical Design template (if any). Location: `docs/design/...`.

**Important**: If the service/module already has an existing technical design, **extend** that file (add a new section, update revision history) instead of creating a new file — avoid fragmentation.

Technical design must clearly link:
- To the PRD (requirement origin)
- To related ADRs (foundational architectural decisions)
- To the applicable convention/engineering docs

**Gate**: `checklists/design-ready.md`.

**Pitfall**: Writing a design without reading existing ADRs → decisions conflict with an ADR → caught at review → must redo.

### Step 4 — ADR (only when needed)
**Triggers for a new ADR**:
- Introducing a new technology/dependency not yet in the stack.
- Changing a fundamental approach (e.g. switching from sync to event-driven).
- Reversing a decision in an Active ADR (must mark the old ADR Superseded).

**No ADR needed for**:
- Choosing class names, route paths, error response shape — already covered by convention.
- Scoping a single feature — already covered by the PRD.

ADRs go to `docs/adr/ADR-NNN-<topic>.md`. Use the project's ADR template. Take the next N (see the highest existing ADR).

### Step 5 — Implementation Plan (MVP-lock)
**Purpose**: Document **execution order**, **dependencies**, and **locked MVP scope**.

Location: `docs/plans/<feature>-implementation-plan.md` (single file is the common convention; per-feature folder is an alternative for large plans).

The plan contains:
- **MVP scope locked** (snapshot of requirements committed for this phase — after this step, scope is not added without going through delta-change).
- **Phase breakdown** by explicit name: `Phase 1 MVP`, `Phase 2 MVP` (do not use bare "MVP").
- **Work packages** (WP-001, WP-002…) — stable delivery slices with outcome, coverage/source refs, coarse prerequisites, and exit condition. Add risk boundaries/decomposition hints only when a non-obvious seam or hazard constrains safe slicing. A work package maps 1:N beads; it is not a pre-authored task graph.
- **Dependencies**: edges between work packages (will map to bead deps).
- **Risks + open questions** when present.
- **Migration/compatibility/rollout/rollback sequencing** when those triggers apply.

**Gate**: `checklists/plan-ready-for-beads.md`. A failing plan forces the converter to invent scope/design; return to the plan instead of compensating with repeated polish.

### Step 6 — Convert plan → Beads
Do NOT do this yourself. Invoke the `converting-plan-to-beads` skill. See `references/beads-handoff.md` for the protocol.

Output: a bead graph with hierarchy, verified dependencies, canonical `Source`/`Requirements`/`Design refs` provenance, and implementation-ready atomic leaves. One work package may map to multiple beads without scope drift.

### Step 7 — Polish Beads
Invoke `polishing-beads` only for converter exceptions, legacy/un-audited graphs, changed beads/frontiers, or an explicit audit request. A successful converter audit can hand off directly to implementation; polish is not a fixed pass quota.

The implementing AI will not read the full plan, so targeted polish repairs context or structure that conversion/preflight found insufficient.

### Step 8 — Implement
Invoke the `implementing-beads` skill. That skill picks the next bead, implements, validates per DoD, closes.

During this:
- Discover new scope → **do not** silently push into the plan. Create a delta-change (see § 4).
- Discover a design flaw → update the technical design + revision history; if it cascades into scope change → delta-change.
- Discover work not in the plan → create a `discovered` bead only for implementation detail within an already-approved outcome. Changed outcome, design, sequencing contract, migration phase, auth policy, or public contract returns to the owning artifact/delta first.

**Feature-close gate**: `checklists/feature-done.md`. Then archive the plan per the project's archive-note template (if any) if the plan has completed its lifecycle.

---

## 4. Delta-Change Pattern

### 4.1 The problem
Plan is approved but reality differs (additional scope, design discovers an obstacle, an unplanned dependency). Two common anti-patterns:

1. **Edit the plan directly**: lose audit trail; later reviewers can't tell what was the original commitment vs what was added later.
2. **Create a new plan**: lose the link to the original plan, old work is orphaned.

### 4.2 Solution: change.md
When you need to change an approved plan, create:

```
docs/plans/<feature>-implementation-plan.md          ← BASELINE, do not edit
docs/plans/<feature>-change-001-<short-name>.md      ← Delta #1
docs/plans/<feature>-change-002-<short-name>.md      ← Delta #2
```

Each change.md uses `templates/change.md` (provided by this skill; the project's `docs/templates/` typically does not have this template).

change.md records:
- **What changes**: before/after, scope added/removed.
- **Why**: a compelling reason (not "because it's convenient").
- **Impact**: which beads are created/closed/changed.
- **Approval**: who approved.

### 4.3 When is a delta enough vs needing a new plan?

| Situation | Delta or New plan |
|---|---|
| Add 1-3 work packages, total growth ≤ 50%, no architecture change | Delta |
| Change 1 decision in the design (same PRD goal) | Delta + update technical design |
| Change the PRD goal, change primary personas | New plan + archive old plan + update PRD |
| Scope grows > 50% of original work package count | New plan (signal: MVP-lock was wrong from the start) |

### 4.4 Applying to Beads
- Small delta → add new beads to the existing graph, link dep to old beads.
- Larger delta → may spawn a new work package in the same graph.
- New plan → new graph, cross-reference via bead description (do not connect edges between two graphs to avoid confusing `bv --robot-ready`).

---

## 5. Variants — why they're separated

Variants are routing presets; risk triggers select the actual artifact modules and gates:

- **lightweight**: clear local work → quick brief and proportional closure; escalate on any override.
- **greenfield**: nothing exists yet → need enough artifact for a new team member to onboard.
- **brownfield**: something is already running → must not break compat; prefer extending existing design.
- **hotfix**: time is critical → incident tracking bead + mandatory post-mortem; route architectural follow-up separately.
- **refactor**: no user-visible change → skip PRD; design and plan are conditional on their risk/delivery triggers.

The trigger matrix in `references/decision-gates.md` is authoritative when a preset and actual risk differ.

---

## 6. Artifact Status Lifecycle

A common convention (projects may customize — read project context):

```
Draft → Review → Accepted → Active → Superseded → Archived
```

- **Draft**: being written, not yet shared.
- **Review**: awaiting feedback, may still change.
- **Accepted** (for ADR, PRD): decision baseline. For an additive PRD amendment with stable goals/personas, move `Accepted → Review`, add REQ/AC + revision history, run `prd-ready`, then return to Accepted only after required approval. Changed goals/personas require a new/revised PRD. `templates/change.md` applies to Active implementation plans, not PRDs.
- **Active** (for design, plan): being implemented / alive.
- **Superseded**: replaced by a newer artifact (link to the newer artifact in the header).
- **Archived**: lifecycle ended; moved to archive folder with a note.

Each gate checks that status is correct for the current phase (see `checklists/`).

---

## 7. Quick Decision Cheatsheet

| Question | Quick answer |
|---|---|
| Need an ADR? | New technology? Reversing an old decision? → Yes. Otherwise link an existing ADR. |
| Need a PRD? | New/unclear product behavior, outcomes, users, or AC → Yes/amend existing (except incident stabilization). |
| Need a technical design? | New architecture/contract/data/security decision or cross-component ambiguity → Yes. |
| Need a conversion plan? | Real prerequisite graph, independently owned outcomes, multi-agent/session handoff, phased rollout, or explicit Beads policy → Yes; run `plan-ready-for-beads`. |
| Need beads? | Use the same deterministic plan triggers above; small local work defaults to direct execution. Converter use always requires a plan. |
| Use delta or new plan? | See § 4.3. |

---

## 8. Further reading

- `references/project-context.md` — schema of what the skill needs to know (MANDATORY at step 0).
- `references/variant-*.md` — concrete steps for the variant in play.
- `references/decision-gates.md` — the spirit of gates, how to ask concisely.
- `references/beads-handoff.md` — protocol for handing off to Beads.
- `references/artifact-map.md` — phase → folder → template lookup.
- `templates/change.md` — delta-change template (skill-provided).
- `templates/prd-minimal.md`, `templates/technical-design-minimal.md`, `templates/plan-minimal.md` — fallback skeletons used only when the project has no equivalent template; each distinguishes always-required core from triggered modules in its gate checklist.
- `checklists/*.md` — gate checklists per phase.
