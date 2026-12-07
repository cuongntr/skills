---
name: delivering-work
description: Carry one ready work item through to done - check it against the real code (GO / SPLIT / BLOCK), implement it, verify in proportion to its risk, record evidence, get an independent check where the risk calls for one, and close it; then close the feature by folding what changed into the living docs. Tracker-neutral - works with beads, Jira, Plane, any other tracker or a markdown file. Use when asked to implement, continue or pick the next work item, task, ticket or bead, to verify or review a finished item, to accept work handed back by another agent, or to close out a feature.
---

# Delivering Work

The task loop: one work item, from ready to done with evidence. It starts from what
`shaping-work` published and ends by handing the result back to the product layer kept
by `product-stewardship`.

The same procedure serves one agent working alone and several agents with separate
roles. Three functions exist either way:

| Function | Does | May be the same agent as |
|---|---|---|
| Implement | preflight, change, verify, hand back with evidence | accept, when working alone |
| Check | read the change with fresh context and try to break it | never the implementer's own session |
| Accept | compare evidence with the acceptance, close the item, integrate | implement, when working alone |

How your harness maps these to sessions, sub-agents or seats is its own business. The
rule that does not bend: whoever checks must not be the context that wrote the change.

Identifiers, the work-package format and file locations are in
[references/conventions.md](references/conventions.md). Tracker commands are in
[references/trackers.md](references/trackers.md).

## What you start from

A work item is a pointer: `FEAT-NNN/WP-NNN`, an outcome, an acceptance, the plan
section, and what to read. Open exactly that:

1. the work package in `plan.md`;
2. the sections named in its `reads`;
3. the code it will change.

A request that `shaping-work` routed as direct has no plan. Then the request is the
work item, its risk is `none`, and its acceptance is whatever the request says must be
true afterwards; write that down in the item before starting. If the code shows that
any risk applies after all, that is a BLOCK back to `shaping-work`, not a larger task.

You will explore more of the code as you go, and you should. What you must not do is
reconstruct the task from old documents: anything with `status: archived` is history,
and a closed feature's design is not a description of the system. For what is true
now, read the living docs.

To pick the next item when none was named: take what the tracker reports as ready, or
compute it from the plan:

```
python3 scripts/work_items.py ready <plan.md> --status-json <statuses.json>   # with a tracker
python3 scripts/work_items.py ready <plan.md>                                 # with none
```

`scripts/` is this skill's folder; run the commands from the root of the project's
repository, and do not copy the scripts into the project ("Running the scripts" in the
conventions). `AGENTS.md` says which tracker the project uses.

## Preflight: GO, SPLIT or BLOCK

Before changing anything, read the code the package touches and state three things:

- **Outcome**: the one observable result, in a sentence.
- **Proof**: the checks that will show it, and that would fail without your change.
- **Way back**: how this is undone, or the named point after which it cannot be.

Then decide:

- **GO**: you can state all three, nothing is undecided, the dependencies are done.
  Set the item to `doing` before the first change, so nobody else picks it up.
- **SPLIT**: the package turns out to hold two outcomes that can be verified and
  reverted separately, and the design is settled. Propose the split in the plan
  (two packages in the fixed format), have whoever accepts work agree, publish the new
  items, then continue with the first.
- **BLOCK**: a product, design or security question is open; the document and the code
  contradict each other; or you cannot name the proof. Stop. Set the item to
  `blocked`, say exactly what is missing and who can supply it.

Do not guess past a BLOCK. A confident guess produces work that passes its own checks
and is wrong, which is the most expensive result this loop can produce.

## Implement

Stay inside the package. Something else that needs fixing becomes a new work item
("Work that is not in a plan" in the tracker reference), not a wider change. Follow the project's conventions in `AGENTS.md`. A choice that is local
and reversible is yours to make and belongs in the code and commit; a choice that is
structural goes back as a BLOCK or a proposed decision.

## Verify in proportion to risk

Waiting for checks is, measured, the largest part of an item's elapsed time, and it
grows as the project grows. Spend it where it buys certainty. The tiers and which one
a package gets from its `risk` are in
[references/verification.md](references/verification.md). In short:

- while working: the checks for what you touched, as often as you like;
- before handing back: the full verification once, only if the package's risk or the
  project's rule calls for it;
- never the same verification twice on the same tree: record the tree hash with the
  result, and whoever comes next reuses it;
- the integration pipeline is the authority for the merged result.

## Hand back with evidence

An item is not done because you say so. Hand back the block in
[templates/evidence.md](templates/evidence.md): the commit, the tree, what was run and
its result, which acceptance criteria pass and what shows it. A test counts as
evidence only if it has been seen failing; see "What counts as evidence" in
[references/verification.md](references/verification.md). Put it in a comment on the
work item, or with no tracker, append it with `work_items.py log`. Then set the item
to `review`. Whoever accepts reads the evidence and the diff, not your summary.

## Independent check

Required when the package's risk is `schema`, `data`, `contract`, `auth` or
`irreversible`, and whenever the project's rule says so. Optional otherwise; sampling a
few `risk: none` items keeps everyone honest. The checker:

- starts from the work package and the diff, with no account from the implementer;
- tries to make it fail: the negative case, the boundary, the concurrent caller, the
  migration run twice, the consumer that was not updated;
- reuses the recorded verification when the tree hash matches, and runs only what was
  not run;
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
- After the second `SEND BACK`, stop fixing. Its `code-error` findings against the
  package are still fixed and checked in a third round, and the third round is the
  last. Whatever it sends back, and every other finding still open, goes to the owner
  sorted by cause, even when you accept your own work: fix nothing more and close
  nothing until the owner decides. A finding that adds a threat, a case or a
  requirement that the design does not name is a `spec-error`. For each open finding
  the owner chooses between three options:
  - fix it in this package, amending the design for a `spec-error`;
  - open a new work item for it;
  - accept the risk.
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

Items with no dependency between them may be in progress together. Then:

- Each item has its own working tree and branch, started from the integration branch
  once its dependencies are integrated there. Two implementers in one working tree
  make the tree hash and every check result unattributable.
- An item is claimed, which sets it to `doing`, when it is picked: before preflight,
  not at GO, and where every implementer reads status from
  ([references/trackers.md](references/trackers.md)). If the claim shows someone else
  has it, take the next one.
- Changes to `plan.md` (a SPLIT, an added package) are made on the integration branch
  by whoever accepts work, not on an item's branch.

## Close the feature

When the last work item of a feature closes, the feature is still open until the
product layer is true again. Follow [references/closing.md](references/closing.md).
