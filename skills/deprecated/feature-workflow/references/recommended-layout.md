# Recommended Layout — For Greenfield Projects

> **When to use this file**: The project does not yet have an established `docs/` layout (greenfield, or initializing docs for the first time). If the project already has a layout (read via `references/project-context.md`) → **follow the project's layout**, do not apply this file.

The layout proposed below crystallizes practice from OpenSpec + DDD + ADR patterns. Optimized for: feature co-location, delta-change traceability, clean domain/architecture separation.

## Proposed structure

```
docs/
├── AGENTS.md                    ← Tier 0: workflow rules for AI agents (de-facto constitution)
├── architecture/
│   ├── overview.md              ← Tier 1: system context, service map, primary sequences
│   ├── tech-stack.md            ← versions + rationale (split from AGENTS.md because update frequency is higher)
│   └── adr/
│       └── ADR-NNN-<topic>.md   ← Architecture Decision Records (nested under architecture)
├── services/
│   └── <service>/
│       ├── prd.md               ← Tier 2: service-level PRD (lives with the service, Accepted long-term)
│       └── design.md            ← Tier 2: per-service technical design
├── domain/
│   ├── data-model.md            ← Tier 2: entities, relationships, bounded contexts
│   └── api-contracts/
│       └── <service>.openapi.yaml ← OpenAPI per service (SoT for the contract)
├── features/
│   └── <scope>/                 ← optional grouping: by service, by year/quarter, or flat
│       └── FEAT-NNN-<slug>/     ← Tier 3–4: per-feature
│           ├── prd.md           ← feature-level PRD (references services/<service>/prd.md)
│           ├── design.md        ← feature-level technical design
│           ├── plan.md          ← MVP scope-lock + phasing
│           └── changes/
│               └── CHG-NNN-<slug>.md ← delta-change (OpenSpec-inspired)
├── operations/
│   ├── runbooks/
│   └── post-mortems/
├── engineering/
│   ├── coding-conventions.md
│   ├── testing-guide.md
│   └── cross-stack-workflow.md  ← if the project is multi-repo (FE + BE)
├── templates/                   ← prd, technical-design, adr, runbook, archive-note, change
└── archive/                     ← obsolete docs + archive-note
```

## Key differences from the common layout (`artifact-map.md`)

| Aspect | Common layout | Recommended layout | Rationale |
|---|---|---|---|
| Feature artifacts | Scattered: `product/`, `design/`, `plans/` | Co-located: `features/FEAT-NNN/{prd,design,plan}.md` | Higher discoverability — everything about a feature in one folder |
| Delta-change | Flat: `plans/<feat>-change-NNN.md` | Co-located: `features/FEAT-NNN/changes/CHG-NNN.md` | No need for global search, scope is clear |
| ADR | `docs/adr/` at top level | `architecture/adr/` nested | ADR is an architecture artifact; nesting is more logical |
| Domain | Not present | Explicit `domain/data-model.md` + `domain/api-contracts/` | Separate domain (WHAT exists) from API spec (HOW we expose) — proper DDD |
| Tech versions | Mixed into AGENTS.md | Split into `architecture/tech-stack.md` | Versions change more often than principles; splitting reduces AGENTS.md churn |
| Service PRD vs Feature PRD | Conflated (only one PRD type) | Two tiers: `services/<svc>/prd.md` (long-lived) vs `features/FEAT-NNN/prd.md` (per-feature, references up) | A single service PRD can spawn many feature PRDs over its lifetime |

## Naming convention

| Type | Pattern | Example |
|---|---|---|
| Feature folder | `FEAT-NNN-<kebab-slug>/` (NNN 3-digit, global increment) | `FEAT-042-totp-mfa/` |
| Feature artifact | `prd.md`, `design.md`, `plan.md` (fixed, no prefix) | `features/FEAT-042-totp-mfa/prd.md` |
| Delta-change | `CHG-NNN-<short>.md` (NNN scoped within the feature) | `changes/CHG-001-fallback-sms.md` |
| ADR | `ADR-NNN-<kebab-topic>.md` (NNN global) | `architecture/adr/ADR-007-event-bus.md` |
| Service PRD | `services/<service>/prd.md` | `services/users/prd.md` |
| Service design | `services/<service>/design.md` | `services/users/design.md` |

## Trade-offs & when NOT to use

**Do not use this layout when:**
- The project already has a different docs structure (migration cost is high — needs its own ADR + plan).
- The project is small (< 10 features) — overhead of `features/<scope>/FEAT-NNN/` isn't worth it vs flat `plans/<feature>.md`.
- The team isn't familiar with OpenSpec / DDD — learning curve for `domain/` + `features/` co-location.

**Risks to know:**
- **Folder explosion**: 200+ feature folders in flat `features/` becomes hard to browse. Mitigation: group by `<scope>` (service, year/quarter, domain).
- **AGENTS.md vs constitution.md drift**: Recommend **keeping only AGENTS.md** as Tier 0. If a human-facing constitution is needed, write it separately and state clearly "AGENTS.md = rendered view for AI".
- **Feature PRD vs Service PRD duplication**: When writing a feature PRD, **reference** the service PRD via relative link rather than copy-paste.

## Linking with the skill

When a greenfield project chooses this layout:
1. Update the project's `docs/AGENTS.md` to declare this layout as the source of truth.
2. The skill's `references/project-context.md` will read AGENTS.md and pick up the layout — nothing to change in the skill.
3. `templates/change.md` (already in the skill) is used directly for `features/FEAT-NNN/changes/CHG-NNN.md`.

## Migrating from the common layout to the recommended layout

Not within the skill's scope. If you want to migrate an existing project:
1. Write an ADR proposing the migration (rationale + impact + cutover plan).
2. Create a separate implementation plan (move files + update cross-links + redirect notes in `archive/`).
3. After migration is done → update `docs/AGENTS.md`, the skill picks it up automatically.
