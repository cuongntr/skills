---
name: feature-workflow
description: End-to-end, risk-based process for delivering a feature or significant change from Intake through optional PRD/design, delivery plan, Beads, implementation, and closure. Use when the user wants to build or plan a feature, write/review delivery artifacts, convert a plan to Beads, or needs clear safety gates without forcing heavy documentation onto local low-risk work. Reads project context and escalates for schema, public contract, auth, cross-stack, architecture, or unclear requirements.
metadata:
  internal: true
---

# Feature Workflow

This skill orchestrates the full lifecycle of a feature in a software project. Goal: **rigorous but not bureaucratic**, **maximum reuse** of existing templates + ADRs + conventions in the project, and **clean handoff** to the three existing bead skills (`converting-plan-to-beads`, `polishing-beads`, `implementing-beads`).

The skill is **stack-agnostic**. Every tech-specific detail (language, framework, build tool, migration tool, auth) the skill **reads from project context** instead of hard-coding. See `references/project-context.md`.

## Step 0 — Read project context (MANDATORY before any phase)

The first time the skill runs in a session, read the project's context to learn folder layout, tech stack, conventions. Priority order:

1. `AGENTS.md` at repo root → project conventions + tech stack.
2. `docs/AGENTS.md` (if present) → docs conventions.
3. `docs/adr/` → active architectural decisions.
4. `docs/engineering/` (if present) → coding/test/db conventions.
5. `docs/templates/` → existing templates (PRD, design, ADR, runbook…).

Details on what to extract and how to handle missing sources: see `references/project-context.md`.

If the project is missing the sources above → ask the user 3-5 short questions to build a mental model. **Do not guess.**

## Resume — "Where am I?" (run when re-entering an in-progress feature)

Feature work spans multiple sessions; context gets compacted and you may not remember the current step. **Do not rely on memory or ask the user to recall.** Reconstruct position from three sources: (a) the latest dated canonical Routing Decision and its supersession links, (b) artifact statuses, and (c) bead graph state. If the Routing Decision is absent or contradicts current risk, re-run Intake and persist a new/superseding result before continuing; never casually edit a frozen artifact to do so.

| Observed on disk | Current step | Next action |
|---|---|---|
| No feature artifact | 1 — Intake | Classify variant + risk triggers; choose the minimum artifact set |
| PRD exists, `Status: Draft` or `Review` | 2 — PRD | Finish PRD, run `checklists/prd-ready.md` |
| PRD `Accepted`, required design absent | 3 — Technical Design | Write/extend design, run `checklists/design-ready.md` |
| Design `Active`, no plan | Path selection | Write a plan only if conversion/coordination is selected; otherwise use the approved brief/direct path |
| Quick brief exists; beads are not required | Direct execution | Implement and run the brief's done check |
| Plan exists with `Status: Draft` | 5 — Plan (refining) | Close only conversion-blocking gaps; `plan-ready-for-beads` PASS activates the plan |
| Plan `Active` with dated `Plan-ready: PASS`, no beads created yet | 6 — Convert to Beads | Hand off to `converting-plan-to-beads` |
| All beads in the current phase `closed` | Gate — feature-done | Close the phase; archive only if every plan phase is complete, otherwise keep Active and prepare the next phase |
| At least one non-closed bead, none `in_progress`; converter reported exceptions, graph is legacy, or frontier changed | 7 — Targeted Audit | Run `polishing-beads` on the affected scope, then implement |
| At least one non-closed bead, none `in_progress`; converter audit passed and nothing changed | 8 — Implement | Run implementer GO/SPLIT/BLOCK preflight on the selected bead |
| Beads exist, some `in_progress` | 8 — Implement | Resume the feature-scoped in-progress bead before selecting new work |
| A `change-NNN` doc exists, `Status: Draft` | Plan drifted | Resolve/accept the delta-change before more beads |

After locating the step, report it in one line — e.g. *"Design is Active and the Routing Decision selects direct execution → continue the approved brief path; no plan is missing."* A conditionally omitted artifact is not missing work.

## Where are you?

After context is loaded, identify the **variant preset** and then apply risk triggers. Variants supply useful defaults; risk determines which artifacts and gates are actually required.

| Signal from user | Variant | File reference |
|---|---|---|
| Small, clear, local, low-risk change | **lightweight** | `references/variant-lightweight.md` |
| "New service", "new module", "first feature of X" | **greenfield** | `references/variant-greenfield.md` |
| "Add an endpoint", "extend service Y", "new feature in existing service" | **brownfield** | `references/variant-brownfield.md` |
| "Production is down", "prod bug", "urgent fix", "post-rollback patch needed" | **hotfix** | `references/variant-hotfix.md` |
| "Refactor", "split module", "rename", "no external behavior change" | **refactor** | `references/variant-refactor.md` |

**When unsure**: ask one question only if the answer changes the artifact/gate path. Otherwise choose the conservative preset and continue.

### Risk-based progressive disclosure (MANDATORY at Intake)

Record effort only as a planning signal; it does not select rigor by itself. Apply the authoritative trigger → artifact/gate → execution matrix in `references/decision-gates.md`. Persist its result in the **first existing feature artifact or tracking item** using that file's Routing Decision block; do not create a separate routing document.

Default paths after applying triggers:

- **Local, clear, low risk** → quick brief + direct execution by default. Use manual beads only when the user/repository explicitly requires tracking or coordination.
- **Moderate delivery with stable intent/design** → concise triggered artifact deltas. A conversion-ready plan is mandatory for a real prerequisite graph, multiple independently owned outcomes, multi-agent/session handoff, phased rollout, or explicit user/repository Beads policy; otherwise use the brief/direct path.
- **Large, ambiguous, or high risk** → phase split and all applicable gates. Work expected to exceed about three weeks is a phase-split warning, not the sole reason for rigor.

Escalate at any time when a new trigger appears. Never downgrade based only on a low estimate; conversely, a long-running but coherent execution atom is not automatically multiple beads. See `references/decision-gates.md` for the applicability model and `references/variant-lightweight.md` for the smallest path.

**Cross-stack note**: if the feature touches **multiple repos / multiple stacks** (e.g. FE repo + BE repo), check whether the project has a doc like `docs/engineering/cross-stack-workflow.md`. If yes, read it before entering Plan. If not present and the project frequently goes cross-stack, propose the user create a durable doc for shared convention (OpenAPI as SoT, codegen, contract test, branch convention) — do not stuff conventions into the skill.

**Scope boundary (be honest about this)**: this skill coordinates work **within the repo/session it runs in**. It does not orchestrate changes across separate repos simultaneously. For a cross-stack feature, annotate work packages with affected stacks and use API-contract-first ordering; the converter assigns `stack:fe` / `stack:be` labels to atomic beads. Actual multi-repo execution still relies on the project's cross-stack convention. If that convention is missing, say so.

## Core philosophy (read before starting any variant)

These are the 5 principles; details and rationale live in `PROCESS.md`. Read `PROCESS.md` if you are unfamiliar with this workflow, or when you need to explain to the user why this order matters.

1. **Clear tiers — no mixing**: Every artifact belongs to exactly one tier (Constitution → Architecture → Domain/API/ADR → PRD → Design → Plan+Tasks). PRD does not contain schemas; design does not contain user personas. Mixing tiers is a sign that scope is not yet understood.
2. **Reuse first, create new last**: ADRs, architecture overviews, conventions already in `docs/` are shared assets. Each feature **links to** them, not copies. If you find yourself writing the same thing for the third feature — promote it to a higher tier.
3. **Gates follow artifacts and risk**: Run a gate only when its artifact/path applies. `plan-ready-for-beads` is mandatory whenever the converter is used; closure evidence is always required but its profile matches the path.
4. **Delta-change when reality drifts from the plan**: Do not edit an approved plan in place. Create a `change.md` recording the delta (see `templates/change.md`). The original plan stays as baseline; the chain of deltas forms the audit trail.
5. **Beads are an execution layer, not a planning layer**: When beads are used, plans remain delivery maps and beads carry executable work. A work package maps 1:N leaves; the converter owns atomic slicing and exact graph edges, never product scope or architecture. Lightweight work may execute directly when project policy permits.

## Overall process (branched, not eight mandatory passes)

```
Read context → Intake + persisted Routing Decision
  ├─ local / clear / low-risk
  │    → quick brief → direct implementation → lightweight closure
  └─ triggered artifacts
       → PRD? [prd-ready] → Design/ADR? [design-ready]
       → choose delivery path
          ├─ one settled atom → brief/direct implementation
          └─ graph/handoff/phases required
               → Plan [plan-ready-for-beads]
               → Convert → targeted Polish only if triggered → Implement
       → matching feature-done closure profile
```

## Your workflow when the user invokes this skill

In this exact order:

### 0. Read project context
First time in the session, read per `references/project-context.md`. Summarize mentally: stack, folder layout, Active ADRs, available convention docs. Use this to substitute placeholders in later checklists.

### 1. Classify the variant
Read the user's message and map to the variant table above. If ambiguous, ask one question to disambiguate. Read the matching variant file — it contains the concrete step list for that variant.

### 2. Scan for reusable context
Before writing any artifact, scan the following sources (specific paths depend on project — adapt to project context):
- `docs/adr/` — any ADR affecting this feature's decisions?
- `docs/architecture/` — where does this feature sit in the overall map?
- `docs/design/` — does the related service/module already have a technical design? If so, prefer **extending** over writing new.
- `docs/product/` — any PRD that already covers part of this feature?
- `docs/engineering/` — conventions to follow.
- `docs/plans/` — any active plan that overlaps?

If you detect duplication, **stop and report to the user** before creating a new artifact. This skill does not create duplicate artifacts.

### 3. Apply only the gates selected at Intake
Self-evaluate each applicable checklist. Do not certify PASS while a required item is unresolved. If the user explicitly accepts the risk of bypassing a gate, record the outcome as `Skipped/Exception` with rationale and provenance; do not call it PASS.

See `references/decision-gates.md` for how to use checklists (concise reporting, do not force the user to answer line by line).

### 4. Map artifacts to docs/ folders
Each artifact has a canonical home. See `references/artifact-map.md`. **Do not create new templates** if the project's `docs/templates/` already has one; only create if truly missing.

### 5. When handing off to Beads
Read `references/beads-handoff.md`. This skill does NOT convert plans to beads itself — it invokes the `converting-plan-to-beads` skill. Before invoking, ensure the plan has passed `checklists/plan-ready-for-beads.md`.

### 6. When reality drifts from the plan
Do not edit an approved plan. Create a `change.md` from `templates/change.md`. See `PROCESS.md` § "Delta-change" for when a delta suffices vs when a new plan is needed.

### 7. Closing the feature
Run the closure profile in `checklists/feature-done.md`: standard for planned/beaded work, lightweight for a quick brief, incident for a hotfix. Update only artifacts that exist or changed. Archive an Active plan only when its lifecycle is complete.

## When NOT to use this skill

- The user asks a single technical question (debug, "what does this function do", "fix a typo") → answer directly.
- An implementation-ready bead graph already exists and routing/plan-ready provenance is established → use `implementing-beads` directly. An Active plan without a graph resumes at conversion.
- Writing a standalone ADR not tied to a new feature → use the project's ADR template directly.
- Changes are documentation-only with no code → no need for this process.

## Structure of this skill

```
SKILL.md           ← you are reading this, entry point + variant router
PROCESS.md         ← long reference: philosophy, 6-tier stack, branched lifecycle, delta-change
references/
  project-context.md      ← schema of what the skill needs to know (read at step 0)
  variant-lightweight.md  ← short path for clear local low-risk work (skip PRD + full Design)
  variant-greenfield.md   ← steps for new service/module
  variant-brownfield.md   ← steps for editing/extending something running (most common case)
  variant-hotfix.md       ← shortened steps for emergencies
  variant-refactor.md     ← steps for internal changes with no user-visible behavior
  decision-gates.md       ← how to use checklists + the spirit of gates
  beads-handoff.md        ← protocol to invoke the 3 existing bead skills
  artifact-map.md         ← phase → folder → template (generic, adapt to project)
templates/
  change.md                    ← delta-change for when an approved plan drifts from reality
  prd-minimal.md               ← fallback PRD skeleton (use only if project has no PRD template)
  technical-design-minimal.md  ← fallback design skeleton (use only if project has no design template)
  plan-minimal.md              ← fallback plan skeleton (use only if project has no plan template)
checklists/
  prd-ready.md            ← gate before moving to design
  design-ready.md         ← gate before moving to plan
  plan-ready-for-beads.md ← gate before converting to beads
  feature-done.md         ← gate to close the feature
```

Read `PROCESS.md` once to understand the philosophy. After that, daily work only needs: project context (once per session) + SKILL.md + variant file + the matching checklist.
