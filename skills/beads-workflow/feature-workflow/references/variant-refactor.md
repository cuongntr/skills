# Variant: Refactor

Use for: **internal** changes that don't create user-visible change. Examples:
- Splitting modules / packages.
- Renaming internal classes / endpoints.
- Improving performance, reducing complexity.
- Swapping internal implementations (keeping the API contract).
- Pushing shared logic into a shared library.

Characteristics: **no PRD needed** (no new user requirement). Needs a **shortened technical design** if the refactor crosses > 1 module/service; not needed if it's purely local cleanup.

## When this is NOT refactor

- **Any** API contract / response shape / client-visible behavior change → **brownfield**.
- Changing a database schema in a way that may affect clients → **brownfield**.
- Changing auth/authorization → **brownfield** (security is user-visible).
- Fixing a bug → **brownfield** or **hotfix**.

If in doubt about "is this visible" → assume yes → use brownfield.

## Philosophy

Refactor has two big risks:
1. **Accidentally changing behavior** (regression).
2. **Scope creep** ("while I'm here let me also do…").

The refactor process is designed to block both: mandatory **regression test coverage** before changing, and a **scope-locked plan** that isn't silently edited.

## Pre-scan checklist

- [ ] `docs/engineering/coding-conventions.md` (if any) — the refactor must move code closer to convention, not further away.
- [ ] Current test coverage of the area to be refactored — sufficient? If not, **write tests first** then refactor.
- [ ] Any in-progress bead/feature touching this area? Avoid conflict.
- [ ] Does the refactor touch a shared library? If yes → coordinate with the library owner + check related ADRs.

## Steps

### 1. Intake
- Describe the change: before → after.
- **Mandatory**: list what is **NOT changing** (API, behavior, schema, error codes). If anything could change that you aren't sure about → wrong variant, use brownfield.
- Refactor purpose: maintainability? performance? preparing for an upcoming feature?
- Estimated effort + risk level.

### 2. Technical Design (shortened or skipped)

**Skip the design** if:
- It is one settled local outcome with no new abstraction/decision, compatibility seam, cross-owner ambiguity, migration/rollout lifecycle, or behavior uncertainty.
- A pure rename/file move has sufficient characterization evidence and no consumed-name compatibility risk.

**Need a shortened design** (1-2 pages, using the project's technical-design template but only filling necessary sections):
- Refactor introduces/removes an abstraction or has cross-module/owner design ambiguity.
- Refactor has a code-path migration (old + new parallel for some time).

Mandatory sections when a design is present:
- Architecture before/after (diagram).
- Migration plan (if old + new run in parallel).
- Compatibility guarantee (what stays the same — evidence/tests).
- Rollback plan.

Location: extend `docs/design/services/<service>.md` (revision history) or create `docs/design/services/<service>-refactor-<topic>.md` if large.

### 3. ADR (if the refactor introduces a new pattern)
If the refactor pushes code to a new shared library or adopts a pattern at the architectural level → ADR.

### 4. Execution brief or Implementation Plan

For a settled rename/move/cleanup that meets the direct-path criteria, use the quick brief in `variant-lightweight.md`; beads are optional unless project policy requires them. Module count alone is not a plan trigger. Create the conversion-ready plan below only when `decision-gates.md` triggers it (for example unresolved cross-module design, real prerequisites, phased rollout, or multi-agent/session handoff).
- Location: `docs/plans/<topic>-refactor-plan.md`.
- **MVP-lock scope**: list which files/modules are in scope, NOT out of scope.
- **Regression test plan**: which tests must pass before/after (golden tests).
- **Migration steps** if old+new run in parallel.
- **Rollback plan**.
- **Definition of Done**: all old tests pass + new tests (for the new structure) pass + benchmarks don't regress (if it's a perf refactor).
- **Gate**: `checklists/plan-ready-for-beads.md` only for the conversion-ready plan path.

### 5-7. Execute
For a quick brief, implement directly or through manual tracking. For a conversion-ready plan, run Beads → Implement; invoke Polish only for converter exceptions, a legacy graph, changed frontier, or an explicit audit request.

Specifically: define reversible checkpoints that keep old tests passing before each shape change. Follow project/user Git policy; a checkpoint does not imply permission to commit. Avoid "change everything in one shot" beads.

## What to SKIP and what NOT to SKIP

| Phase | Refactor |
|---|---|
| PRD | SKIP |
| Technical design | May skip (see § 2) |
| ADR | Only when introducing a new pattern |
| Implementation plan | Required when converter/coordination is needed; quick brief is enough for local low-risk work |
| Regression test | **DO NOT SKIP** — most important |
| Beads | Required by project policy or when converter/dependency tracking is used |
| Revision history of related docs | **DO NOT SKIP** if the refactor changes structures already documented |

## Pitfalls specific to refactor

- **Scope creep**: signal is the PR growing larger. Cut early — create a separate bead for out-of-scope work.
- **No regression tests before refactoring**: refactoring without tests → you have no way to know the refactor is correct. Write tests first, refactor after.
- **"Accidental" behavior changes**: accidentally swapping error codes, normalizing whitespace, changing JSON field order. All of these are user-visible. Must have diff tests.
- **Big-bang migration**: change everything in one large patch. Split into steps that can each be merged + rolled back individually.
- **Forgetting to update docs**: refactor renames a class/module → grep `docs/` for the old name → update or remove the reference.

## Typical output

```
docs/design/services/<service>.md       [if design was triggered]
docs/plans/<topic>-refactor-plan.md     [if converter/coordination was used]
  or docs/plans/<topic>-quick.md        [local low-risk path]
<beads dir>                             [if tracking/conversion was used]
<service source dir>                    [code refactor + test coverage]
```
