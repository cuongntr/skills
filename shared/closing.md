# Closing a feature

Work items closing does not close the feature. A feature is a transaction against the
product layer: until the living docs say what is now true, the next agent will build on
a description of a system that no longer exists.

## 1. Is it done?

- Every work item of the feature is `done` with evidence, or was dropped by an approved
  change.
- Every acceptance criterion in the brief or PRD is covered by evidence. List any that
  is not; an uncovered criterion is either unfinished work or a requirement to remove
  with the owner's agreement.
- The integration pipeline is green on the merged result.
- Where the feature serves a product goal with stated evidence, say what was observed.
  "Tests pass" shows the code does what was specified; it does not show the goal moved.
  If the evidence can only come from use, say that it is still owed and where it will
  be recorded.

## 2. Fold it back

First note the size in bytes of `AGENTS.md` and of each living document (`wc -c`); the
report gives them before and after.

Open the design's "What changes in the living docs" section and make each statement
true in its home. Then check the rest:

| If the feature … | Then update |
|---|---|
| added or moved a part, a boundary or a contract | `docs/architecture/overview.md` |
| relied on a structural decision | check its row is under "In force" in `docs/decisions.md`. One that exists only in the design or the code goes under "Proposed" and into the report; only the owner moves it |
| introduced a rule that must always hold | `docs/invariants.md`, with the check that enforces it |
| introduced or renamed a concept | `docs/product/glossary.md` |
| changed or dropped a product-wide requirement or goal, through an approved change | `docs/product/prd.md`, as that change approved it. Anything not yet approved goes to the owner in the report, not into the file |
| changed how to build, run or verify | `AGENTS.md`, within its budget |
| changed what comes next | `docs/roadmap.md` |

The owner accepted the design, and with it what its "What changes in the living docs"
section lists: write that as it stands. What the feature built beyond that list, the
owner has not seen:

- when it only describes what the code now does and contradicts nothing in force (a rule
  with the test that enforces it, a term), write it, and name it in the report as not in
  the design;
- when it contradicts a decision in force, an invariant or a boundary the overview
  states, do not write it as true and do not change the decision. Put it to the owner in
  the report: change the code, or replace the decision.

Write the living docs in the product's own terms, as a description of the system now.
Do not write "FEAT-012 added …"; history is in git and in the archived feature folder.

Keep the overview at the level of its parts: what each part does and owns, its
boundaries and contracts, its tables in a line each. Columns, step-by-step flows and
algorithms stay in the code and the archived design; point to them. Folding back
replaces as well as adds.

## 3. Delete

- Remove from the living docs everything the feature made false. Old and new text side
  by side is how agents end up following the old one.
- Remove open questions that were answered. Turn the ones that remain into work items.
- Remove decision rows the owner has replaced, and set their long-form files to `archived`.
- If `AGENTS.md` grew, take something out of it.

## 4. Archive

Set `status: archived` on every document in the feature's folder. Leave the folder
where it is: its history is useful, and its status tells every later reader not to
treat it as current.

## 5. Report

Report in a few lines:

- what the product can do now that it could not before;
- the local choices worth the owner knowing about, and every proposal still waiting for them;
- what the fold-back wrote that the design did not list, and what it held back because it
  contradicts something in force;
- evidence still owed;
- the causes recorded on items that were blocked or sent back, counted by label, and
  what was changed so the commonest one does not recur;
- follow-up work items opened;
- the living docs' size before and after, and the document that grew most;
- how many features have closed since the last direction review
  (`docs/research/direction-review-NNN.md`, or ever if there is none), and each product
  goal whose evidence has still not been observed. From three features, or when a
  phase ends, say that a direction review is due.

This report is what the owner reads instead of the diff.
