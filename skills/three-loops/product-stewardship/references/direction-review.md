# Direction review

A feature review asks whether one change was built correctly. This review asks whether
the sum of the changes is still the product the owner wants, and whether the repository
can still carry it. Run it read-only and report; changes follow from the owner's answer.

"Since the last review" means since the last report under `docs/research/` was
committed. The first review covers everything.

Use a different model or harness from the one that did most of the building when you
can. A reviewer that shares the builder's habits shares its blind spots.

## 1. Are we building what the PRD says?

- For each goal (`G-NNN`): what evidence exists today that it is met, partly met or
  untouched? Evidence is something observed (a passing scenario, a pilot, a measurement),
  not the existence of code.
- For each feature closed since the last review: which goal did it serve? List any that
  served none.
- For each non-goal: has anything been built that crosses it?
- What did real use, a demo or a pilot show that the PRD does not yet reflect?

## 2. Is the structure still the right one?

- Which decisions in the register were replaced since the last review, and why? Several
  replacements around one area mean the premise there is wrong, not the details.
- Which invariants are listed as `not enforced yet`? Which were broken and by what?
- Where does the code contradict the architecture overview? Decide per case which one is
  wrong.
- If the answers point at the foundation rather than at details, ask for a full premise
  audit (`architecture-premise-audit`, where installed) instead of patching.

## 3. Do the living docs still tell the truth?

- For each living document: when did it last change, and what closed since then that
  should have changed it?
- Run `python3 scripts/docs_lint.py <repo>`.
- Sizes: `AGENTS.md` against its budget; the register's row count and how many rows are
  local choices that do not belong there; living documents nobody has opened or changed
  in the period.
- Open questions older than one phase: answer, turn into work items, or delete.

## 4. Can a fresh agent work from them?

Give an agent with no prior context only `AGENTS.md` and the living set, and ask:

1. What is this product, for whom, and what will it not do?
2. Which rules must never be broken, and how would you find out if you broke one?
3. Where would you look before changing <a named area>?
4. What comes next, and what does it wait on?

Compare the answers with the owner's. Each wrong or missing answer is a defect in a
named document, not in the agent. Name the document in the report.

## Report

Lead with one verdict: `ON COURSE`, `CORRECT COURSE` (name the corrections) or
`STOP AND DECIDE` (name the decision). Then:

- the decisions the owner must make, each with the options and your recommendation;
- what to delete, merge or correct in the living set;
- rules that should move from prose into a check;
- what was not examined.

Save the report as `docs/research/direction-review-NNN.md` (`type: research`), numbered
in order. Keep it to what changes an action. An unranked list of observations is not a
review.
