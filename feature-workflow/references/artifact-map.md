# Artifact Map — Phase → Folder → Template

A quick lookup when you need to know: "Which phase am I in, which artifact, where does it go, which template?"

**Golden rule**: If the project's `docs/templates/` already has a suitable template → use it. Do not create new templates in this skill. If the project has **no** suitable template, this skill provides minimal fallbacks in `templates/`: `prd-minimal.md`, `technical-design-minimal.md`, `plan-minimal.md`, and `change.md` (delta-change). Each fallback aligns with its gate's always-required core and conditional modules. Prefer the project's own template whenever one exists.

**Note**: The folder layout below is a common pattern. Projects may place things differently — read project context (`references/project-context.md`) to learn the current project's actual layout.

**For greenfield projects** (projects without an established docs layout): see `references/recommended-layout.md` — proposes a more opinionated layout (feature co-location, ADR nested, explicit domain, OpenSpec-style delta-change). Do not apply to projects with an established layout.

## Mapping table (common pattern)

| Phase | Artifact | Folder | Template | Status lifecycle |
|---|---|---|---|---|
| Intake | (no artifact) | — | — | — |
| PRD | Service-level PRD | `docs/product/services/<service>-<feature>-prd.md` or edit existing `<service>-prd.md` | project's `docs/templates/prd.md`, else `templates/prd-minimal.md` | Draft → Review → Accepted |
| PRD | Platform-level PRD | `docs/product/<feature>.md` | project's `docs/templates/prd.md`, else `templates/prd-minimal.md` | Draft → Review → Accepted |
| Architecture (rare) | Update overview | `docs/architecture/overview.md` | — (extend existing) | Active (update revision history) |
| ADR | Architecture decision | `docs/adr/ADR-NNN-<topic>.md` | project's `docs/templates/adr.md` | Draft → Accepted → (Superseded) |
| Technical Design | Backend service | `docs/design/services/<service>.md` or `<service>-<feature>.md` | project's `docs/templates/technical-design.md`, else `templates/technical-design-minimal.md` | Draft → Active → Superseded → Archived |
| Technical Design | Platform / frontend | `docs/design/platform/<feature>.md` | project's `docs/templates/technical-design.md`, else `templates/technical-design-minimal.md` | Draft → Active → Superseded → Archived |
| Implementation Plan | Per-feature plan | `docs/plans/<feature>-implementation-plan.md` | project's plan template if any, else `templates/plan-minimal.md` (in this skill) | Draft → Active → Archived / Superseded |
| Delta-Change | Edit an approved plan | `docs/plans/<feature>-change-NNN-<short>.md` | `templates/change.md` (in this skill) | Draft → Accepted → Applied |
| Beads | Executable tasks | project's beads dir (per project context) | (br/bv/bd) | Beads lifecycle |
| Post-mortem (hotfix) | Incident note | `docs/operations/post-mortems/<incident>.md` or the runbook folder | project's `docs/templates/runbook.md` if applicable | Active |
| Archive note | Obsolete doc | `docs/archive/<original-name>-archive-note.md` | project's `docs/templates/archive-note.md` | Archived |

## Common folder layout

Most projects use a layout similar to the following (read the project's `docs/AGENTS.md` for specifics):

```
docs/
├── adr/            ← Architecture Decision Records
├── api/            ← API contracts (OpenAPI specs, schemas)
├── architecture/   ← overview, system diagrams
├── archive/        ← old docs
├── design/
│   ├── platform/   ← for frontend / shared platform
│   └── services/   ← per-service designs
├── engineering/    ← coding-conventions, new-service-guide, testing-guide
├── operations/     ← runbook, setup, env
├── plans/          ← single-file plan per feature (common convention)
├── product/        ← platform-prd
│   └── services/   ← per-service PRD
├── templates/      ← templates (prd, technical-design, adr, runbook, archive-note)
└── AGENTS.md       ← docs workflow rules (mandatory read before editing docs)
```

If the current project has a different layout (e.g. merges `architecture/` into `design/`, or uses per-feature plan folders instead of single-file) → adapt. Don't try to enforce the common layout.

## Naming convention (common pattern)

| Type | Pattern | Example |
|---|---|---|
| ADR | `ADR-NNN-<kebab-topic>.md` (NNN 3-digit, incrementing) | `ADR-007-event-bus.md` |
| Service PRD | `<service>-prd.md` | `users-service-prd.md` |
| Feature PRD (new) | `<service>-<feature>-prd.md` | `users-service-mfa-prd.md` |
| Service technical design | `<service>.md` | `users-service.md` |
| Feature technical design | `<service>-<feature>.md` | `users-service-mfa.md` |
| Implementation plan | `<feature>-implementation-plan.md` | `mfa-implementation-plan.md` |
| Refactor plan | `<topic>-refactor-plan.md` | `db-config-refactor-plan.md` |
| Delta-change | `<feature>-change-NNN-<short>.md` | `mfa-change-001-totp-fallback.md` |

## When unsure which folder

- Ask: is this artifact **for product, technical, operational, or decision**?
  - Product → `product/`
  - Technical (how-to-build) → `design/`
  - Operational (how-to-run) → `operations/`
  - Decision (why we chose X) → `adr/`
  - Implementation tracking → `plans/`
- If still unsure → read the project's `docs/AGENTS.md` or ask the user.

## When an artifact spans multiple folders

E.g. a feature needs PRD + technical design + ADR + plan.
→ Create each artifact in its correct folder. **Do not** merge them into one file. Each tier has a different lifecycle (PRD Accepted long-term, plan Archived after done).

Link between artifacts via **relative Markdown links**.

## Do NOT create files here

- **beads dir**: only beads, no Markdown plans here. Plans go in `docs/plans/`.
- **`services/<service>/docs/` or per-service docs**: usually discouraged. Push docs to the shared `docs/` to avoid fragmentation. (Unless the project context says otherwise.)
- **`docs/README.md`**: this is an index, only update links, do not paste long content.
