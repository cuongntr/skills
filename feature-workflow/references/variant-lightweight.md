# Variant: lightweight

Short path for small features with clear scope and no architectural touch. Goal: **keep the workflow spirit** (reuse conventions, link existing ADRs, clean handoff) while **dropping unnecessary overhead**.

## When to use

All of the following:

- Scope: 1-2 modules / 1 UI page / 1-2 endpoints or equivalent.
- NO new ADR needed (no new architectural decision).
- NOT a major backward-compat impact (no public API break, no main-schema change).
- The user has a clear idea of what to do (no long discovery).

Typical examples:
- Adding dark mode (tokens + toggle + persistence).
- Adding 1 column to a list page + a filter.
- Bulk label/copy change + i18n keys.
- Improving loading state / empty state for 1 screen.
- Adding 1 simple CRUD endpoint following an existing pattern.

Conversely, these signals mean the quick brief cannot replace their owning artifact/gate (the authoritative routing matrix is in `references/decision-gates.md`). After that gate passes, the same compact execution brief may still support direct delivery when the result is one settled atom and no plan trigger applies:
- Data model change (migration, RLS, new index), even if implementation looks short.
- Public/consumed API contract or response-shape change.
- Auth / authorization change.
- Adding a new external service integration (needs ADR + contract test).
- Cross-stack coordination (FE + BE + worker all change).
- Unclear requirements, needs discovery.

## Lightweight process (4 steps)

```
1. Context check (5-10 min)    → read conventions + reusable assets
2. Short plan (½ page)          → docs/plans/<feature>-quick.md
3. Implement directly (manual beads only when explicitly requested)
4. Done check                   → 3-line checklist (see below)
```

### Step 1 — Context check

- Read `AGENTS.md` (if not read in this session).
- Quick scan of the related module: are there reusable patterns? Naming/styling conventions?
- Any ADR that affects this (e.g. ADR-XXX on theming, ADR-YYY on i18n)? If yes, link in the plan.

You do NOT need to read the full architecture overview or all ADRs.

### Step 2 — Short plan

Create `docs/plans/<feature>-quick.md` (or equivalent per project layout) with a short template:

```markdown
# <Feature> — Quick Plan

## Routing Decision
- Variant preset: lightweight
- Triggered risks: <none, or already-resolved matrix rows>
- Required artifacts/gates: <quick brief + lightweight closure, plus owning artifacts/gates already passed>
- Execution path: direct
- Exceptions: none
- Decided: <YYYY-MM-DD — owner>
- Supersedes: none

**Scope**: <1-2 sentence precise scope description>
**Out of scope**: <1-2 things NOT being done — to prevent creep>
**Estimate**: <X days>

## Approach
<3-5 bullets on the approach, references to existing modules/ADRs>

## Tasks
- [ ] T1: <short task>
- [ ] T2: ...

## Verify
<1-2 sentences: how to test, edge cases to check>
```

You do NOT need: full PRD, full technical design, artifact gates, or the converter pipeline (unless a risk trigger appears or project policy requires a conversion-ready graph).

### Step 3 — Implement

Default to direct execution:

- **Directly**: if delivery remains one or a few settled atoms with no plan trigger, code directly per the brief. Small changes do not require Beads.
- **Manual beads, by exception**: only when the user/repository explicitly requests tracking or coordination. Each implementable manual bead must contain objective/context, scope, components, prerequisites, constraints, validation/DoD, primary proof, reversibility/containment, `Source: <quick-plan>#Tn`, `Requirements: <IDs or N/A>`, and `Design refs: <links or N/A>`. Do not invoke `converting-plan-to-beads` at this size.

#### Mini atomicity check (before direct/manual beads)

Before coding directly or creating manual beads, run a quick atomicity check:
- [ ] Each task has one observable outcome and one cohesive proof.
- [ ] A project-approved revert/disable/containment path is known for the change.
- [ ] No unresolved decision can materially change the approach.
- [ ] Split only independent outcomes or distinct lifecycle/evidence domains; do not split by files, layers, duration, or "one sitting".
- [ ] Dependencies between tasks are explicit (T1 → T2).

This is a lightweight check, not a full gate. If it reveals issues, split the task before coding.

### Step 4 — Done check

A 3-line checklist:

- [ ] All plan tasks checked.
- [ ] Plan's verify steps executed (manual or auto test).
- [ ] Updated relevant docs if there were changes to conventions/i18n keys/style tokens.

Use the **lightweight closure profile** in `checklists/feature-done.md`; only the three checks above apply, not the standard plan/bead sections.

## When to escalate to brownfield/greenfield

If during the work you discover:
- A new ADR is needed → stop implementing, write the ADR first.
- Scope grew > 2x the original estimate → stop, reassess the variant (may switch to brownfield).
- Discovered cross-stack impact not anticipated → stop, read `references/variant-brownfield.md`.
- The task remains one coherent low-risk outcome but simply takes longer than expected → keep the path; duration alone is not escalation.

For moderate work with stable requirements/design but more coordination than this quick path supports, do not invent a `medium` variant: add only the triggered PRD/design delta and use a conversion-ready plan if a dependency graph or agent handoff is useful. Resume from whichever artifact is now on disk per `SKILL.md`.

Lightweight does not mean "sloppy" — it means **same spirit, right dosage**.

## Anti-patterns

- **Process theater**: applying 3 gates + PRD + Design to a 2-day feature. Useless, demotivating, erodes trust in the skill.
- **No-plan**: skipping even the short plan and coding directly. Loses audit trail, easy scope creep, hard to review.
- **Half-PRD**: writing a half-baked PRD (3 lines) just "to have a PRD". Worse than no PRD — creates the illusion of having spec'd it.

A ½-page short plan is just right for lightweight: it forces you to define Out-of-scope and Verify, the two things most often forgotten.
