---
name: shaping-work
description: Turn a request into work that is ready to build - route it by risk, write only the documents that risk calls for (brief, PRD, spike, technical design, plan), have each one independently reviewed, and publish the plan's work packages as work items in whatever tracker the project uses. Use when the user wants to build, plan or scope a feature or significant change, write or review a brief, PRD, design or plan, run a spike or technical experiment before committing to a design, change scope after acceptance, or turn a plan into work items, tasks, tickets or beads.
---

# Shaping Work

The feature loop: from a request to a set of work items that someone else, with no
memory of this conversation, can build correctly. It ends where `delivering-work`
begins. The product layer it reads from and must stay consistent with is kept by
`product-stewardship`.

What this loop protects against: building the wrong thing well, deciding something
expensive by accident, and handing over work that cannot be done without guessing.
What it must not become: documents written because a template had a section for them.

Names, identifiers, frontmatter, file locations and the work-package format are in
[references/conventions.md](references/conventions.md). Follow them exactly; other
agents and the scripts depend on them.

## Find where you are

State is on disk, never in the conversation. Before doing anything:

1. Read `AGENTS.md`, then the route it gives for this kind of task.
2. If the request names or implies a feature, open `docs/features/FEAT-NNN-*/`. The
   `status` of each document there tells you what is settled.
3. If the project has living docs (`docs/product/`, `docs/architecture/`,
   `docs/decisions.md`, `docs/invariants.md`), read the parts the request touches. A
   brief that contradicts them is wrong before it is written.

A project without the product layer is not blocked. Shape the work, and say once that
`product-stewardship` would set the layer up.

## Challenge the premise first

Agents are inclined to build what they are asked. Before shaping, answer in two or
three lines, and tell the user if any answer is weak:

- Which product goal (`G-NNN`) does this serve? Quote the goal's evidence line from
  the PRD and say what of it this would change. A goal named without its evidence is
  a weak answer.
- What is the cheapest way to learn whether it is worth building?
- What simpler thing would meet the need, and what does this break or complicate?

If it would change no goal's evidence, or `docs/roadmap.md` puts other work next, say
so at the top of the reply and let the owner choose: build it or not, and before or
after what. A feature being shaped is in the roadmap: where the owner chose, or where
you propose, marked as proposed, until they choose.

## Route by risk, not by size

How much to write depends on what could go wrong, not on how long the work is. A large
but local change needs almost nothing; a ten-line schema change needs a design. The
triggers and what each one requires are in
[references/routing.md](references/routing.md). Record the route once, in the brief or
PRD; no other document repeats it.

The direct route writes nothing: the request itself is the work item, at `risk: none`,
and goes straight to `delivering-work`. Every other route ends in a plan, even when the
plan has one work package, because the package is what carries the risk label and the
acceptance to whoever builds it.

## The documents

| Document | Answers | Write it when |
|---|---|---|
| `brief.md` | what, why, what is out, how we will know | always, unless the route is "direct" |
| `prd.md` | the same, in more structure | instead of a brief, when there are several requirements or actors |
| a spike in `docs/research/` | a technical unknown that could change the approach | before any design that would otherwise guess |
| `design.md` | how, where it is expensive to be wrong | a routing trigger says so |
| `plan.md` | in what order, as work packages | always, unless the route is "direct"; one package is enough |

Templates are in [templates/](templates/). Rules that hold for all of them:

- **Open with the decisions the owner must make, and only those.** The owner's
  attention is the scarcest resource; a document that buries its three real decisions
  in thirty pages will be accepted unread. Direction (what it is for, its scope) and
  structure (anything expensive to reverse: where data lives, a contract, a boundary, a
  new dependency) are the owner's. Put each as its own item, with the options, your
  recommendation and what changing it later would cost. A choice local to the feature
  (layout, wording, naming, an algorithm) is yours: write it as chosen, not as an item
  to approve. Never ask the owner to accept the remaining items together. Everything
  else in the document is reviewable by an agent.
- **Size follows the number of decisions, not the template.** Delete every section
  that has nothing to say. A design is as long as its decisions, contracts and risks
  need, and no longer.
- **Do not restate.** A design links to the brief; a plan links to the design. One
  fact, one home.
- **Acceptance must be able to fail.** "Works correctly" is not a criterion. A named
  scenario with an observable result is.
- **Write for a reader with no context.** They have the repository and this document.
  If a term is not in the glossary, define it or add it there.
- **A structural choice is a proposal until the owner accepts it.** When a design or a
  spike makes one, add its row under "Proposed" in `docs/decisions.md` then, and cite
  the `D` number. Nothing may be built on it before the owner moves it to "In force".

## Spike before you design around a guess

When the right approach depends on something nobody knows yet (does this library do
it, is this fast enough, can this agent report that event), trial code answers faster
and more truthfully than a design written on assumption. Use
[templates/spike.md](templates/spike.md): the question, a timebox, the conditions that
count as pass, and the rule that reverses the proposal. Spike code is thrown away; the
note in `docs/research/` and the resulting decision row are what remain.

## The plan

A plan is a list of work packages in the fixed format, plus the scope it locks. Each
package must be an execution atom (defined in the conventions): one outcome, checks
that can be blamed on it alone, a way back, nothing undecided. Then:

- Order the packages so the first ones deliver a thin slice that runs end to end.
  Integration problems found on the last day are the expensive ones.
- Give each package its `risk`. It decides how much verification and review the
  package gets later, so it is not a formality.
- Point `reads` at sections, not whole documents. The implementer will explore the
  code on their own; what they cannot discover is which decision and which contract
  bind this package.
- Changes to one screen, command or module are one package, however many items the
  request lists, and it takes the risk of its riskiest part. Split only where another
  package needs one part first, or where parts in different places differ in risk.
  Every package pays a full verification, a merge and its review.

Check it mechanically before anyone reviews it:

```
python3 scripts/work_items.py check docs/features/FEAT-NNN-slug/plan.md
```

`scripts/` is this skill's folder; run the command from the root of the project's
repository, and do not copy the script into the project ("Running the script" in the
conventions).

## Independent review

The author of a document cannot be the one who passes it; the same context that wrote
the gap will read past it. Each document that work will rely on is reviewed by an agent
with fresh context, using [references/review.md](references/review.md). For designs
and plans that carry a structural or security risk, use a different model or harness
from the author's when one is available.

Then the owner accepts. Which documents the owner must accept personally, and which
may become `active` on a passed review, is the project's rule; without one, the owner
accepts the brief or PRD and the design, and a plan becomes `active` on a passed
review.

## Publish the work items

When the plan is `active`:

```
python3 scripts/work_items.py export docs/features/FEAT-NNN-slug/plan.md --json
```

Create one item per work package in the project's tracker, following
[references/trackers.md](references/trackers.md). The item is a pointer to the plan
section, not a copy of it. With no tracker, run `work_items.py init`. From here the
tracker holds status and the plan holds content; hand over to `delivering-work`.

## Changing course after acceptance

Work in progress points at the plan, so the plan must stay true.

- A correction that changes no scope, contract or decision: edit the plan or design in
  place and update the affected work items. Git records the change.
- A change of scope, of a contract, or of a decision the owner accepted: write
  `changes/CHG-NNN-slug.md` from [templates/change.md](templates/change.md), get the
  owner's approval, then edit the documents in place and update the work items. The
  change file records the approval; the documents record the truth.

Results of spikes, evidence from test runs and notes from investigations are not
changes. They go in `docs/research/` or in the work item's evidence.

## When the user wants to skip something

Say in a sentence or two what the skipped step protects against, then do as they ask.
Record it as skipped with the reason in the document's "Decisions needed" or in the
work item. Never record a skipped review as passed.
