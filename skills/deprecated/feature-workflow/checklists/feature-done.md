# Gate: Feature Done

**Gate question**: "Has the feature completed its lifecycle? Can we declare done, archive the plan, close tracking?"

The skill self-evaluates. Report concisely to the user.

**Stack-agnostic note**: specific build/test commands depend on the project (read project context). Substitute placeholders with concrete commands when reporting the gate.

## Select one closure profile

| Profile | Applies to | Required evidence |
|---|---|---|
| **Standard** | Active implementation plan and/or converted bead graph | All applicable sections below |
| **Lightweight** | Quick brief with direct or manually tracked execution | Brief tasks complete; verify steps pass; relevant docs updated; no plan/bead/PRD fields invented |
| **Incident** | Hotfix | Fix/regression evidence, deploy/rollback signals, monitoring evidence, incident tracking, mandatory post-mortem/follow-ups |

Within the selected profile, classify checks as **required always**, **required when applicable**, or **warning/telemetry**. Mark a conditional item `N/A — <reason>`; absent artifacts are not failures when the selected path intentionally omitted them.

### Lightweight profile procedure

Run only: quick-brief tasks complete, its scoped verify steps pass, and relevant docs are updated. Then apply any triggered contract/auth/data evidence below. Do not require standard plan/bead lifecycle fields.

### Incident profile procedure

Require fix/regression evidence, deploy/rollback signals, monitoring evidence, incident tracking and post-mortem/follow-ups. Apply triggered contract/auth/data evidence if the hotfix changed those boundaries. Do not require skipped PRD/design/plan artifacts.

The sections below are the **Standard profile**, plus shared triggered safety evidence explicitly named as applying to all profiles.

## Standard — Code & Test

> **Verification legend**: each item is either `[agent]` (the agent runs it and reports real output) or `[confirm]` (the agent cannot truly verify alone — it must ask the user / read CI output, not silently tick the box). Never mark a `[confirm]` item as passed without evidence — that is exactly the gate-theater this skill warns against.

- [ ] `[agent]` **All beads** in the feature/phase scope are closed when beads were used: use an installed-tool-supported status list/export and verify zero non-closed leaves, parents, or coordinators. `ready`/triage is only a supplemental frontier check; an empty ready set can also mean blocked work or a cycle.
- [ ] `[agent]` **Build passes**: run the project's build command (per AGENTS.md, e.g. `./gradlew :services:<svc>:build`, `pnpm --filter <pkg> build`, `go build ./...`).
- [ ] `[agent]` **Tests pass**: run the project's test command.
- [ ] `[agent]` **Compile / type check passes** (if a compiled language or one with a type checker).
- [ ] `[agent]` **Lint** (if configured) passes.
- [ ] `[agent]` **Coverage** meets target if the plan committed one (e.g. 70-80%).

## Standard — Acceptance

- [ ] `[agent]` All acceptance criteria in the governing PRD/brief/plan are met — verify via tests/output where possible.
- [ ] `[confirm]` The phase **exit criteria** are met when a phased plan exists.
- [ ] `[confirm]` **Migration** (if any) applied successfully on the target environment (dev/staging) — not just locally. The agent usually cannot reach staging; confirm with the user or CI/CD output.
- [ ] `[confirm]` **Backward compatibility** verified when a consumed/public contract or persisted format changed: old consumers still work or the approved deprecation/cutover condition is met.

## Triggered safety evidence — all profiles when applicable

- [ ] **Public/consumed contract**: identified consumer/contract proof passed; compatibility/deprecation evidence matches the approved design.
- [ ] **Auth/security**: negative authorization/authentication evidence passed; required review/approval was actually performed or remains an explicit blocker.
- [ ] **Schema/data**: migration/backfill/cutover verification and irreversible-point containment evidence are present for the phases executed.
- [ ] **R3**: accountable risk owner and rehearsal selected/declined decision are recorded. If declined, alternative containment/evidence was executed; never infer approval or rehearsal.

## Standard — Documentation

- [ ] **PRD** revision history updated if an existing PRD was amended.
- [ ] **Technical Design** revision history updated if a design exists and changed during implementation.
- [ ] **Plan** revision history updated with "Phase X completed YYYY-MM-DD" when a plan exists.
- [ ] New **ADRs** (if any) marked Accepted.
- [ ] **Delta-change** files (if any): all status = Applied.
- [ ] **Runbook / operations docs** updated if the feature added an ops-relevant component (job, scheduled task, external dep).
- [ ] **API doc** (if the project has `docs/api/` or equivalent) updated with the new endpoints.

## Standard — Cleanup

- [ ] **Discovered beads** (label `discovered`): either closed, converted into a follow-up feature with its own plan, or explicitly deferred (recorded in the backlog).
- [ ] **TODOs** in code have bead IDs or are resolved (no bare TODOs).
- [ ] **Feature flags** (if any): either rolled out 100%, or have a clear rollout plan.
- [ ] **Temporary code** (workaround, mock) removed or tracked by a follow-up bead.

## Standard — Knowledge transfer

- [ ] If the feature introduced a reusable pattern → documented in `docs/engineering/` or covered by an ADR.
- [ ] If the feature exposed a convention gap → raised (may be a follow-up bead, doesn't need to be fixed at this gate).

## Lightweight workflow feedback (telemetry, not bureaucracy)

This section is **informational** — it does not block the gate. It collects signals to improve the workflow itself. Answer concisely (1-2 sentences each) if the information is readily available; skip if not.

- [ ] **Post-start splits**: were any work packages split after implementation started? If yes, why? (e.g. "WP-003 split into 3 beads because hidden dependency on schema migration")
- [ ] **Hidden dependencies**: any dependency discovered during implementation that was not in the plan? (e.g. "bead-005 needed a config change in service Y that wasn't anticipated")
- [ ] **Reopen/review loops**: any bead reopened after being closed? How many? Root cause? (e.g. "bead-007 reopened once — AC was incomplete")
- [ ] **Scope drift signals**: did any delta-change feel like it should have been in the original plan? (e.g. "change-001 added TOTP fallback — should have been in Phase 1 scope")
- [ ] **Polish effectiveness**: were the targeted polish passes sufficient, or did beads still lack context during implementation?

These signals feed back into the workflow design. They are not a performance review.

## Archive the plan (standard profile with an Active plan only)

After all the above pass:

1. Update plan: Status → `Archived`.
2. Append a final entry to Revision History: done date, link to final commit/PR, link to feature tag (if any).
3. Decide:
   - **First phase of a multi-phase plan**: keep the plan in `docs/plans/` (Active for the next phase), don't archive.
   - **Plan with all phases completed**: move to `docs/archive/` (if the project has this folder), create an archive note per the project's template (e.g. `docs/templates/archive-note.md` if present).
4. Update `docs/README.md` or relevant index if the plan was linked as Active.

## Decision: is the plan truly done or just one phase done?

| Situation | Action |
|---|---|
| Plan has multiple phases, only Phase 1 MVP done | Plan stays Active, revision history adds "Phase 1 MVP completed". Phase 2 may run with (possibly) a delta-change. |
| Plan has only Phase 1, done | Archive the plan. |
| Plan is superseded by another plan | Status → `Superseded`, link the replacement plan, move to `docs/archive/`. |

## How to report gate result

```
Gate: feature-done

Required — Code & Test:
  ✓ 18/18 beads closed
  ✓ build + test + type check green
  ✓ Coverage 78% (target 75%)

Required — Acceptance:
  ✓ REQ-001..REQ-005 AC pass
  ✓ Migration v8 applied on staging
  ✗ Backward compat: legacy client not yet verified (only tested with the new client)

Required — Documentation:
  ✓ Technical design revision updated
  ✓ Plan revision: "Phase 1 MVP completed 2026-05-22"
  ✗ Runbook not updated even though this phase added a new scheduled job

Required — Cleanup:
  ✓ No pending discovered beads
  ✓ No bare TODOs

Verdict: FAIL (2 required).
Suggestion: verify backward compat with legacy client, update runbook for the scheduled job, then the gate will pass and the plan can be archived.
```

## After the gate passes

1. Notify the user the feature is done.
2. Ask (or auto-decide if obvious) whether to create:
   - A plan for the next Phase?
   - Follow-up beads for the deferred discovered work?
   - PR / release notes?
3. The `feature-workflow` skill ends this lifecycle.
