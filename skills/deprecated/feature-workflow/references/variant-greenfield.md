# Variant: Greenfield

Use for: a **new service/module** (no code yet, no design), or the **first feature** in that new service/module.

Characteristics: nothing to reuse from a running system → normally triggers PRD, Design, and a conversion-ready Plan so a new team can onboard. The risk matrix still controls conditional modules; do not invent APIs, persistence, diagrams, or ADRs the service does not need.

## When this is NOT greenfield

- "I want to add an endpoint" → service already running → **brownfield**, not greenfield.
- "I want to refactor the structure of an existing service" → **refactor**.
- Unless the user explicitly says "brand new service" or is creating a new service folder.

## Scan checklist before writing anything

Greenfield does not mean "write from scratch". Mandatory pre-read (paths depend on project context):

- [ ] `docs/architecture/overview.md` — where does the new service fit in the overall map?
- [ ] `docs/adr/` — which ADRs apply to the new service? (Especially ADRs on backend platform, shared libraries, gateway pattern.)
- [ ] `docs/engineering/` — any "new service guide" or scaffold doc? **Read carefully if present** (usually contains a scaffold template to follow).
- [ ] `docs/engineering/coding-conventions.md`, `docs/engineering/testing-guide.md` (if any) — mandatory standards.
- [ ] `docs/design/` — which services already have designs? Reference as templates.
- [ ] Source of 1-2 running services — real patterns for config, security, db, exception handling.

If you find the new service **overlaps capability** with a running service → stop, ask the user to consider extending the old service instead of creating a new one.

## Steps (full)

### 1. Intake
- Identify: service name (per project base package convention — read project context), bounded context, owner team.
- Check for duplication with running services.
- Decide high-level MVP scope (3-5 core capabilities, no more).

### 2. PRD
- Location: per the folder convention (e.g. `docs/product/services/<service>-prd.md`).
- Template: project's `docs/templates/prd.md` if present; otherwise this skill's fallback `templates/prd-minimal.md`.
- Must fill: REQ-NNN (with AC), boundaries, phase roadmap (`Phase 1 MVP`, `Phase 2 MVP`…), plus personas/journeys when behavior depends on them.
- Link to the platform-level PRD (if any) to show which platform goal this new service contributes to.
- **Gate**: `checklists/prd-ready.md`.

### 3. ADR (if needed)
Greenfield services often **drag in** a new ADR because of:
- Database choice (if different from the stack's default).
- Integration pattern choice (REST? Event-driven? Both?).
- Auth mode choice (which realm? Internal vs External?).

If the decision **differs** from an existing ADR → create a new ADR and mark the related ADR Superseded (rare).
If the decision **extends** an existing ADR (e.g. ADR picked the framework, new service just confirms compliance) → no new ADR needed, link from the technical design is enough.

### 4. Technical Design
- Location: `docs/design/services/<service>.md` (or per the project's folder convention).
- Template: project's `docs/templates/technical-design.md` if present; otherwise this skill's fallback `templates/technical-design-minimal.md`.
- Must include:
  - Data model when the service owns persistence.
  - API/consumed contract when the service exposes one.
  - Interaction flows where ordering/failure behavior is non-obvious.
  - Testing strategy (per the project's test convention — adapt: in-memory, testcontainer, mock…).
- Link to ADRs + engineering conventions.
- **Gate**: `checklists/design-ready.md`.

### 5. Implementation Plan
- Location: `docs/plans/<service>-implementation-plan.md` (or per-feature folder if the plan is large).
- Phase 1 MVP of a greenfield typically includes:
  - Scaffold (per the project's new-service-guide if present).
  - First schema migration version (per the project's migration tool).
  - 1-2 core capabilities end-to-end.
  - Wire up auth provider, logging/MDC, global exception handler, basic observability.
- **MVP-lock**: must explicitly state what is IN Phase 1 MVP and what is deferred to Phase 2.
- **Gate**: `checklists/plan-ready-for-beads.md`.

### 6-8. Execute
Greenfield work normally triggers a plan/converter path because it establishes architecture, service boundaries, or phased delivery. Run Beads → Implement; invoke Polish only for converter exceptions, a changed/legacy graph, or an explicit audit request. See `references/beads-handoff.md`.

## Pitfalls specific to greenfield

- **Over-scoping Phase 1**: greenfield easily turns into "while we're here let's also do…". Principle: Phase 1 MVP must be thin enough to demo end-to-end + deployable. Everything else pushed to Phase 2.
- **Skipping the project's new-service-guide**: if the project has a scaffold guide (usually very detailed, long), skipping = redo at review.
- **Inventing new conventions**: if you find yourself "defining how to do X" while X is not in `docs/engineering/` — double-check. If genuinely missing and worth standardizing → push to ADR or update the engineering doc, don't silently bake into the service.
- **Missing ADR for a real decision**: check new technology or reversed architecture choices. Do not create an ADR merely because the service is greenfield.

## Expected output after this variant

```
docs/product/services/<service>-prd.md          [Accepted]
docs/design/services/<service>.md               [Active]
docs/adr/ADR-NNN-...md                          [Accepted, if any]
docs/plans/<service>-implementation-plan.md     [Active → Archived after done]
<beads dir>                                     [bead graph for Phase 1 MVP]
<service source dir>                            [scaffold + Phase 1 MVP code]
```
