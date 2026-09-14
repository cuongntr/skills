# Change Request — [Short delta name]

> Use this template when an **Accepted/Active Implementation Plan** needs to change (scope, design, dependency, timeline). Do NOT edit the original plan directly — create this delta file.
>
> File location: `docs/plans/<feature>-change-NNN-<short-name>.md` (NNN increments per feature).
>
> Delete this quote block once filled.

---

| Field | Value |
|---|---|
| Change ID | `<feature>-change-NNN` |
| Short name | [e.g. "Add TOTP fallback"] |
| Original plan | [relative link to `<feature>-implementation-plan.md`] |
| Status | Draft / Review / Accepted / Applied / Rejected |
| Owner | [name / team] |
| Created | YYYY-MM-DD |
| Accepted | YYYY-MM-DD (fill when moving to Accepted) |
| Applied | YYYY-MM-DD (fill when the delta has been executed in the codebase + beads) |

## 1. Change summary (1-3 sentences)

[State clearly: the plan originally intended A, now it's changing to B. One short paragraph, not deep technical detail.]

## 2. Compelling reason

[Why must this change? "Because it's convenient" is not acceptable. Valid reasons:
- Discovered new technical / business constraint.
- Change in requirement from user / stakeholder.
- Discovered gap in the original design.
- External dependency changed.

Cite the source if any: link to ticket, conversation, incident.]

## 3. What changes — Before / After

### Before (per the original plan)

[Quote a short excerpt from the original plan — copy verbatim or summarize the affected section. If scope, list affected REQ-NNN / work packages.]

### After (per this delta)

[Describe the new state. Concrete enough that the reader sees the delta clearly.]

### Concrete diff

| Aspect | Before | After |
|---|---|---|
| Scope | [e.g. 5 work packages] | [e.g. 7 work packages (added WP-004, WP-005)] |
| Architecture | [e.g. sync call to service A] | [e.g. async via event Z] |
| Dependency | [e.g. depends on bead-001] | [e.g. adds dependency on bead-014] |
| Timeline | [e.g. Phase 1 MVP] | [e.g. split into Phase 1a + 1b] |
| API contract | [if any] | [if any] |
| Data model | [if any] | [if any] |

## 4. Impact

### Affected beads

| Bead ID | Action | Reason |
|---|---|---|
| bd-NNNN | NEW | [why added] |
| bd-NNNN | UPDATE description | [what changed] |
| bd-NNNN | CLOSE as superseded | [replaced by bd-MMMM] |
| bd-NNNN | DEP add: bd-XXXX | [why] |

### Other affected artifacts

- [ ] PRD: needs update? If yes, link + which section.
- [ ] Technical design: needs update? If yes, link + which section.
- [ ] ADR: override / need a new ADR?
- [ ] Migration / schema: any schema migration version change? (Per the project's migration tool — Flyway/Liquibase/Prisma/Alembic/…)
- [ ] API contract: any breaking compat change? Need a new version (v2)?

### Risk delta

[New risks introduced by this delta. If there are no significant new risks, state "none".]

## 5. Out of scope for this delta

[Things the user might think are in this delta but actually aren't. Prevent scope creep from the delta itself.]

## 6. Approval

> **Solo / agent mode**: if the change is made by a single developer or agent with no separate reviewers, collapse this to one line — `Approved-by: <name>, YYYY-MM-DD` — instead of leaving four empty role checkboxes (empty checkboxes are meaningless noise). Use the multi-role list below only when those roles actually exist on the team.

- [ ] Original plan owner approves: [name, date]
- [ ] Related service tech lead approves: [name, date]
- [ ] (If touching PRD scope) Product owner approves: [name, date]
- [ ] (If touching ADR) Architect approves: [name, date]

## 7. Apply plan

[After Accepted, concrete steps to apply the delta:
1. Update beads per the table in § 4.
2. Update artifacts per § 4 (PRD/design/ADR if needed).
3. Update the original plan's revision history with a line referencing this delta.
4. Mark Status = Applied + fill in the Applied date.]

## 8. Things deliberately NOT changed

[After consideration, things that initially seem to require change but were deliberately kept. Note them so future readers don't re-litigate.

Example: "Considered swapping the DB driver as well — decided to keep it because the risk outweighs the benefit for this phase."]

## 9. Revision History

| Date | Author | Change |
|---|---|---|
| YYYY-MM-DD | [name] | Created Draft |
| YYYY-MM-DD | [name] | Moved to Review |
| YYYY-MM-DD | [name] | Accepted |
| YYYY-MM-DD | [name] | Applied |

---

## Appendix — When a delta is enough vs needing a new plan

Quick reference (details in `PROCESS.md` § 4.3):

- Delta is enough for added scope only when: add 1-3 work packages, total growth ≤ 50%, no architecture change, and no change to PRD goals or primary personas.
- Delta + Technical Design update when: one design decision changes but the PRD goal remains the same.
- New plan when: PRD goals/personas change, scope grows > 50%, or the architecture/scope change exceeds the delta cases above.
