# Variant: Brownfield

Use for: **adding a new capability or making a significant change** in a service/module that is **already running** (has design, has data, may have users).

This is **the most common case** in most projects after the first service is in production.

Characteristics: most artifacts are reused (architecture, ADR, existing service technical design). The goal is to **extend, not parallel-create**, and to **not break backward compatibility**.

## When this is NOT brownfield

- Internal change with no user-visible effect → **refactor**.
- Brand new service → **greenfield**.
- Bug crashing prod → **hotfix**.

## Scan checklist before writing anything

Brownfield demands the most discipline here — risk of duplication / conflict with existing artifacts is highest.

- [ ] **Related service's technical design** — `docs/design/services/<service>.md`. Already exists? → plan to **extend** that file, do not create a new one.
- [ ] **Related service's PRD** — `docs/product/services/<service>-prd.md`. Is the new capability in the current PRD scope? If yes → extend; if it's an entirely new scope → may need a supplemental PRD (see § "PRD extension vs new PRD").
- [ ] **ADR** — does the new feature touch any decision? (e.g. adding an event broker — does it conflict with the integration-pattern ADR?)
- [ ] **Active plans** — `docs/plans/`. Any plan currently running with overlap? If yes → coordinate with the owner, don't create a second plan.
- [ ] **In-progress beads** — `bv --robot-triage` or equivalent. Any related beads still open? This feature may already be tracked.
- [ ] **Migration history** — service's migration folder (location depends on project). Take the next version for the migration tool. Check whether any pending schema changes exist.
- [ ] **Existing entities/endpoints** — avoid creating entities with the same names, avoid endpoint clashes, avoid breaking response-shape changes.

## Steps

### 1. Intake
- Which service? Which capability? User-visible?
- Affects a running API contract? (If yes → versioning or backward-compat plan needed.)
- Any data migration?
- Any auth/authorization change?

### 2. PRD — Extension or new PRD?

**PRD extension** (common case): the new capability is a natural extension of the Accepted PRD scope.
- Action: move the PRD to `Review`, add REQ-NNN + AC, update revision history, and run `prd-ready`. Return to `Accepted` only after the amendment passes and receives the required approval. This is allowed only while goals/personas remain stable.
- Don't create a separate PRD file for every small feature.

**New PRD**: the feature is large enough to have its own personas/journeys, or is an entirely new capability vs the service's original scope.
- Action: create `docs/product/services/<service>-<feature>-prd.md`, link to the original service PRD in the header.
- Gate `prd-ready`.

**No PRD artifact needed** when accepted requirements/AC already exist and product intent is unchanged. Link that source from any design/plan. A changed goal, persona, or unclear behavior requires a new/revised PRD.

### 3. Technical Design — Extension is the default

**Default**: extend `docs/design/services/<service>.md`.
- Add a "Phase X — <feature>" section at the end of the file (or inside the Architecture section if it's a sub-component).
- Update data model, API spec, sequence diagrams.
- Update revision history with a description of the delta.
- Keep status Active.

**Create a separate design file** only when:
- The feature is large enough to have its own architectural sub-system (e.g. adding an event-sourcing layer).
- Or the feature spans multiple services.
- Location: `docs/design/services/<service>-<feature>.md`, link to the original service design.

Run `checklists/design-ready.md` when the feature changes design. A small endpoint following a settled internal pattern may use the existing design/code reference instead. When triggered, pay special attention to:
- Clear backward compatibility plan.
- Migration strategy if schema is touched.
- Authorization changes if the auth provider is touched.

### 4. ADR (rarely needed in brownfield)

Brownfield usually doesn't need a new ADR because architectural decisions are already in place. Only create an ADR if:
- Introducing new technology (e.g. adding a new cache layer, new message broker to a service that didn't have one).
- Reversing a decision in an Active ADR (mark old one Superseded).

### 5. Implementation Plan (when conversion/coordination is needed)
- Location: `docs/plans/<feature>-implementation-plan.md` (single file is the common convention).
- Must have:
  - **MVP-lock** scope (which REQ-NNN, which AC are in this Phase).
  - **Backward-compat checklist** when consumed contracts change.
  - **Migration plan** when persistence changes.
  - **Dependencies** on other beads/features (if any).
  - **Rollback/containment plan** when rollout, state, or compatibility risk requires it.
  - **Per-WP exit condition**.
- **Gate**: `checklists/plan-ready-for-beads.md` is mandatory when the converter is used. Otherwise use a quick execution brief whenever delivery is one settled atom and no plan trigger applies, even when PRD/design was triggered first.

### 6-8. Execute
For one settled direct atom, implement from the approved brief/design. When the Routing Decision selects a graph/handoff path, run Beads → Implement and invoke Polish only on its documented triggers. See `references/beads-handoff.md`.

## Pitfalls specific to brownfield

- **Creating parallel design files instead of extending**: After 3 features there will be 4 overlapping design files; no one knows which is the source of truth. Extending must be the default.
- **Skipping backward compatibility**: silently changing response shape → breaks clients. Every API contract change must have a backward-compat section in the technical design.
- **Non-idempotent / non-rollback-able migration**: schema migrations are usually one-way; must test against real data or a snapshot.
- **Authorization drift**: adding endpoints but forgetting role/scope checks → security hole.
- **Not updating revision history**: long-lived artifacts (PRD, design) must have revision history updated on every significant edit.

## Typical output after this variant

Only triggered artifacts are present; a quick low-risk extension may have just a brief and code, while migration/contract/auth/cross-stack work normally has the full applicable set.

```
docs/product/services/<service>-prd.md          [if amended/new]
docs/design/services/<service>.md               [if design changed]
docs/plans/<feature>-implementation-plan.md     [if converter used]
<beads dir>                                     [if tracking/conversion used]
<service source dir>                            [code change + schema migration]
```
