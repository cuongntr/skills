---
name: delivering-work
description: Carry one ready work item through to done - check it against the real code (GO / SPLIT / BLOCK), implement it, verify in proportion to its risk, record evidence, get an independent check where the risk calls for one, and close it; then close the feature by folding what changed into the living docs. Tracker-neutral - works with beads, Jira, Plane, any other tracker or a markdown file. Use when asked to implement, continue or pick the next work item, task, ticket or bead, to verify or review a finished item, to accept work handed back by another agent, or to close out a feature.
---

# Delivering Work

The task loop: one work item, from ready to done with evidence. It starts from what
`shaping-work` published and ends by handing the result back to the product layer kept
by `product-stewardship`. Three functions exist whether one agent does the work or
several:

| Function | Does | May be the same agent as |
|---|---|---|
| Implement | preflight, change, verify, hand back with evidence | accept, when working alone |
| Check | read the change with fresh context and try to break it | never the implementer's own session |
| Accept | compare evidence with the acceptance, close the item, integrate | implement, when working alone |

How your harness maps these to sessions, sub-agents or seats is its own business. The
rule that does not bend: whoever checks must not be the context that wrote the change.

When another agent implements or checks, its brief gives a path to this `SKILL.md` that
the agent can open from where it works, usually the absolute path you loaded it from,
and asks it to follow it; names the item, its function and what it leaves to others
(the implementer does not merge or close, the checker does not change the code); and
adds only what the skill cannot know: the working tree, the branch, this machine's
commands. Do not restate the skill's rules in a brief: a copy drifts from the skill and
goes stale when it changes.

Read a reference when the step in hand needs it, not all of them up front:
identifiers, the work-package format and file locations are in
[references/conventions.md](references/conventions.md); the commands of the tracker
`AGENTS.md` names are in [references/trackers.md](references/trackers.md).

## What you start from

A work item is a pointer: `FEAT-NNN/WP-NNN`, an outcome, an acceptance, the plan
section, and what to read. Open exactly that: the work package in `plan.md`, the
sections named in its `reads`, and the code it will change. Explore more of the code as
you go, but do not rebuild the task from old documents: anything with
`status: archived` is history, not a description of the system. For what is true now,
read the living docs.

A request that `shaping-work` routed as direct has no plan. Then the request is the
work item, its risk is `none`, and its acceptance is whatever the request says must be
true afterwards; write that down in the item before starting. If the code shows that
any risk applies after all, that is a BLOCK back to `shaping-work`, not a larger task.

To pick the next item when none was named: take what the tracker reports as ready, or
compute it from the plan:

```
python3 scripts/work_items.py ready <plan.md> --status-json <statuses.json>   # with a tracker
python3 scripts/work_items.py ready <plan.md>                                 # with none
```

`scripts/` is this skill's folder; run the commands from the root of the project's
repository, and do not copy the script into the project ("Running the script" in the
conventions).

## Preflight: GO, SPLIT or BLOCK

Before changing anything, read the code the package touches and state the **outcome**
(the one observable result), the **proof** (the checks that will show it and would fail
without your change) and the **way back** (how this is undone, or the named point after
which it cannot be). Then decide:

- **GO**: you can state all three, nothing is undecided, the dependencies are done.
  Set the item to `doing` before the first change; when other items are in progress at
  the same time, it was claimed earlier ([references/parallel-work.md](references/parallel-work.md)).
- **SPLIT**: the package holds two outcomes that can be verified and reverted
  separately, and the design is settled. Propose the split in the plan (two packages in
  the fixed format), have whoever accepts work agree, publish the new items, then
  continue with the first.
- **BLOCK**: a product, design or security question is open; the document and the code
  contradict each other; or you cannot name the proof. Stop without guessing. Set the
  item to `blocked` and record the blocking block of
  [templates/evidence.md](templates/evidence.md): exactly what is missing, who can
  supply it, and its cause label from "Accept and close".

## Implement

Stay inside the package: something else that needs fixing becomes a new work item
("Work that is not in a plan" in the tracker reference). Follow the project's
conventions in `AGENTS.md`. A local, reversible choice is yours and belongs in the code
and commit; a structural one goes back as a BLOCK or a proposed decision.

Write one test per acceptance criterion, at the cheapest layer that can see it fail,
plus one for an invariant the change could break, and no second test of the same
behaviour at another layer ("How many tests" in
[references/verification.md](references/verification.md)).

When the item is a defect, find where the bad value is first produced or let in, and
fix it there. Do not teach a reader to accept a value it rejects or misreads: that
changes how every stored record is read, the correct ones included. Change the reader
only when the value is one the system must accept, such as a valid format another
program writes. Records already stored in the bad form are the owner's data: list them
with what each would become and ask; do not rewrite them in this item.

## Verify in proportion to risk

The tiers, and which one a package gets from its `risk`, are in
[references/verification.md](references/verification.md). In short:

- while working: the checks for what you touched, as often as you like;
- the full verification once per tree, by whoever records it: before handing back if
  the package's risk or the project's rule calls for it, unless a later step (a gate
  before merge) runs it on the same tree; never a partial copy of it;
- never the same verification twice on the same tree: record the tree hash with the
  result, and whoever comes next reuses it;
- the integration pipeline is the authority for the merged result.

## Hand back with evidence

Hand back the block in [templates/evidence.md](templates/evidence.md): the commit, the
tree, what was run and its result, which acceptance criteria pass and what shows it. A
test counts as evidence only if it has been seen failing; see "What counts as evidence"
in [references/verification.md](references/verification.md). Put it in a comment on the
work item, or with no tracker, append it with `work_items.py log`. Then set the item to
`review`. Whoever accepts reads the evidence and the diff, not your summary.

## Independent check

Required when the package's risk is `schema`, `data`, `contract`, `auth` or
`irreversible`, and whenever the project's rule says so. Optional otherwise; sampling a
few `risk: none` items keeps everyone honest. The checker:

- starts from the work package and the diff, with no account from the implementer;
- tries to make it fail: the negative case, the boundary, the concurrent caller, the
  migration run twice, the consumer that was not updated;
- reuses the recorded verification when the tree hash matches, and runs only what was
  not run; it never runs the full verification itself, which is either recorded or
  still to come from a later step such as the gate before merge;
- answers `PASS` or `SEND BACK` with findings, each as: where, what is wrong, what it
  causes, the fix, and what it breaks: an acceptance criterion, a section of the design
  or an invariant. A finding that breaks none of them is marked `beyond the package`.

For `auth` and `irreversible`, use a different model or harness from the implementer's
when one is available.

### Rounds

A check that keeps finding something new does not converge by itself. Each round
widens what the package is asked to guard against, and the package grows without
anyone deciding it should.

- After a `SEND BACK`, the next round gets the previous findings and the diff since the
  tree it checked. It confirms each finding is fixed and tries to break the fix. It does
  not read the whole package again.
- A change after a `PASS`, a cleanup included, is checked the same way: only its diff.
- A finding marked `beyond the package` is not fixed inside it. It becomes a new work
  item or a question for the owner.
- Before you fix anything a `SEND BACK` lists, judge each finding's cause yourself
  against the package's acceptance criteria and design, and write your cause next to
  it. The checker's cause is its claim, not yours. A finding is a `code-error` only
  when it names an acceptance criterion, a design statement or an invariant, and the
  code does not do what that text says. A finding that names none of them, or that
  adds a threat, a case or a requirement the design does not name, is a `spec-error`,
  whatever cause the checker wrote. A `spec-error` is not fixed in the next round: it
  goes to the owner with the choices below.
- After the second `SEND BACK`, stop fixing. Its findings that you judged `code-error`
  are still fixed and checked in a third round, and the third round is the last.
  Whatever it sends back, and every other finding still open, goes to the owner
  sorted by cause, even when you accept your own work: fix nothing more and close
  nothing until the owner decides. For each open finding the owner chooses between
  three options:
  - fix it in this package, amending the design for a `spec-error`;
  - open a new work item for it;
  - accept the risk.
- Unless `AGENTS.md` already holds the owner's standing answer for such a finding, ask
  with the question whether the answer should stand for later packages too, for
  example "a code-error the last round leaves against the package: fix it in the
  package without asking". A standing answer is a rule of the project: write it under
  Rules in `AGENTS.md`.
- A risk the owner accepts is written in the evidence under `RISK ACCEPTED`, with who
  accepted it. It is never left out silently.

## Accept and close

Close the item when the evidence covers every acceptance criterion, as "What counts as
evidence" in references/verification.md defines it, and any required check passed.
Record the close with the commit and what was verified. If work is sent back or
blocked, record why with one cause label, so the project learns where its problems
come from:

| Cause | Means | Fix it in |
|---|---|---|
| `missing-context` | the implementer could not have known | the living docs, the plan's `reads`, or a new check |
| `spec-error` | the brief, design or plan was wrong or contradictory | that document, through `shaping-work` |
| `code-error` | the change was wrong against a correct spec | the code |
| `environment` | tooling, access or flaky checks | the tooling |

A lesson is fixed where it can prevent the next mistake. It is not appended to
`AGENTS.md`.

## Several items at once

Before a second item is in progress alongside another, follow
[references/parallel-work.md](references/parallel-work.md).

## Close the feature

When the last work item of a feature closes, the feature is still open until the
product layer is true again. Follow [references/closing.md](references/closing.md).
