# Variant: Hotfix

Use for: a **bug affecting production** or a **newly discovered regression** that needs an urgent fix.

Characteristics: **time is critical**. Most full-process gates are deliberately bypassed. In exchange: incident tracking + a mandatory post-mortem. After stabilization, update only artifacts whose documented behavior/design changed and route architectural follow-up separately.

## When this is NOT hotfix

- "Bug but not urgent" → use **brownfield**; don't bypass gates without reason.
- "Urgent new feature" → business pressure ≠ hotfix. Still needs a quick PRD + quick design.
- "Fix a typo in docs" → no need for this variant.

A serious hotfix means: an open incident, customers being impacted, or ongoing data corruption.

## Response format (CRITICAL)

When the user is in an incident, do NOT return a multi-section document-style response with "Step 1 / Step 2 / Step 3…". That is process theater — slow and hard to scan during a fire.

**Right format**:
- Short bullet list, action-oriented, each bullet a concrete action.
- Place the "3 questions: root cause / rollback / parallel" up front, terse.
- Then an action checklist `[ ]` for the team to tick.
- Total response should be < 80 lines. If longer → trim explanations, keep actions.
- No decorative headers, no emoji, no "Philosophy" section.

**Wrong format** (don't do this): 6 numbered Step 1..Step 6 sections with prose explanation of each — that's the greenfield/brownfield style, not appropriate for an incident.

## Rollback plan — MANDATORY to state before deploying the fix

Before merging/deploying any fix, state clearly:
- **Rollback command/action** if the fix causes new problems (revert which commit, redeploy which version, or toggle which flag).
- **Signals to decide on rollback** (specific metric/alert within N minutes after deploy).
- **Who has authority to pull the rollback trigger** without further approval.

This is not optional — always state it in the response, even for a small fix.

## Philosophy

In a hotfix, **reducing the risk of an incorrect fix > speed of fix**. This skill does not encourage bypassing every gate — it encourages **minimal gates in the right places**.

Three mandatory questions before committing the fix:
1. **What is the root cause?** (Don't fix symptoms before understanding cause.)
2. **Is there a rollback path?** (If the fix makes things worse?)
3. **Is anyone else fixing in parallel?** (Avoid two overlapping PRs.)

## Steps (shortened)

### 1. Triage (instead of full Intake)
- Confirm the incident: severity, scope (how many users/requests), started when.
- Open a hotfix issue in Beads immediately (e.g. `br create --title="HOTFIX: <short>" --type=bug --priority=0` or equivalent).
- Persist the compact Routing Decision from `references/decision-gates.md` in that incident bead/tracking item (`hotfix`, incident path, skipped artifact gates, mandatory closure/post-mortem).
- Notify whoever needs to know (via the team channel — this skill does not ping for you).

### 2. Reproduce + Root cause
- **Mandatory reproduce** before fixing. If you can't reproduce, write clear steps for someone else to try.
- Find root cause, not just symptom. Document in the bead.

### 3. Minimal fix
- Fix at the minimum scope needed to put out the fire.
- **Do not** combine refactor / cleanup into a hotfix.
- **Do not** change API contracts in a hotfix (unless the contract itself is the source of the bug).

#### Bead structure for hotfix
Use one hotfix bead when fix, regression proof, and rollout form one coherent checkpoint. Use a parent/coordinator with bounded children only when outcomes are independently reviewable:
- Fix implementation.
- Distinct regression/reproduction harness when it has independent value.
- Rollout/monitoring when it has a separate owner, timing window, or rollback lifecycle.

Each child needs its own outcome, evidence, and rollback/containment path. Close the parent/coordinator only after child evidence and incident tracking are complete. Keep the graph as small as incident safety allows; if decomposition reveals broad scope or architecture work, stabilize first and route the long-term change through brownfield.

### 4. Test
- Test reproduce → confirm fix.
- Regression test for at least 2-3 related cases.
- If possible, write a test covering the bug so it doesn't recur.

### 5. Deploy + Monitor
- Roll out per the ops team SOP.
- Monitor metrics for at least 30 minutes after deploy.

### 6. Post-mortem (MANDATORY — do not skip)
After stabilization, within 48h:

- Create an entry in `docs/operations/` (or the project's runbook/post-mortem folder) recording:
  - Incident timeline.
  - Root cause.
  - Fix applied.
  - Why the bug reached prod (test gap? review gap? monitoring gap?).
  - Action items to prevent recurrence (may create follow-up beads).

- If the hotfix revealed an **architectural problem** → create a bead/feature via the full brownfield flow for the long-term fix. The hotfix is just a short-term patch.

- If the hotfix revealed a **convention problem** → update `docs/engineering/` or create an ADR.

## What to SKIP and what NOT to SKIP

| Phase | Hotfix |
|---|---|
| PRD | SKIP |
| Technical design | SKIP (unless the fix is architectural) |
| ADR | SKIP (defer to post-mortem if needed) |
| Implementation plan | SKIP (use the incident item + sub-tasks if needed) |
| Incident tracking | **DO NOT SKIP** — use the active incident tool/item; Beads are optional unless that is the project's incident tracker |
| Test | **DO NOT SKIP** |
| Post-mortem | **DO NOT SKIP** |
| Revision history of related docs | **DO NOT SKIP** (if the hotfix changes behavior already documented) |

Close with the **incident** profile in `checklists/feature-done.md`; do not fail closure because the intentionally skipped PRD/design/plan artifacts are absent.

## Pitfalls specific to hotfix

- **Scope gradually expands**: "while we're at it, let's also fix…" → large patch, hard to review, high risk. Keep scope tight.
- **Skipping post-mortem**: bug after bug. Post-mortem is the most expensive part but creates the most value.
- **Hotfix becomes a permanent workaround**: if the fix is a band-aid, must create a follow-up bead for the long-term fix; don't let it slip.
- **Not updating technical design / PRD after a hotfix that changes behavior**: causes drift between docs and code.

## Expected output

```
<beads dir>                                     [hotfix bead + follow-up bead if any]
<service source dir>                            [fix + test]
docs/operations/post-mortems/<incident>.md (or the equivalent folder per project)
docs/design/services/<service>.md               [revision history updated if behavior changed]
```
