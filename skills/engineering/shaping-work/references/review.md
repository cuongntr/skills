# Independent review

A review counts only when the reviewer did not write the document and does not share
the author's working context. An author re-reading their own text sees what they meant.

## Who reviews

- A fresh session or sub-agent that receives the document and the repository, not the
  conversation that produced it.
- For a design or plan with `auth`, `schema`, `data`, `contract` or `irreversible`
  risk, and for anything that sets direction: a different model or harness from the
  author's when one is available. Same model, same blind spots.
- The owner is not the reviewer. The review exists so the owner only has to decide.

## What the reviewer gets

Give the reviewer the path to the document, this file, and nothing that argues for the
document. The reviewer reads what the document cites (product PRD, decisions,
invariants, the design a plan points to) and the code it will change.

## What to check

Check substance, not the presence of sections. A section that says nothing fails.

**Brief or PRD**

- Does it serve a stated product goal, and does it stay inside the non-goals?
- Should this be built at all? Name the simpler alternative and why it is or is not
  enough.
- Can each acceptance criterion fail? Could two people disagree on whether it passed?
- Is anything decided here that belongs to design (schemas, signatures, technology)?
- Are the owner's decisions listed at the top, and are they the real ones?

**Design**

- Does it contradict a decision in force, an invariant, or the architecture overview?
  If it means to change one, does it say so?
- For each choice that is expensive to reverse: are the alternatives and the reason
  written, and is it headed for the decision register?
- For each contract it changes: who consumes it, what stays compatible, and what check
  proves that?
- For each risk: is there a response, or only a description?
- Does it guess where a spike would know?
- Does it say what the living docs must say once this ships?

**Plan**

- Run `python3 scripts/work_items.py check <plan.md>`. A failure is a finding.
- Is each package an execution atom? Look for one screen, command or module split
  over several packages, for one outcome split by layer or file, and for parts in
  different places and of different risk held in one package. Several outcomes on one
  screen, command or module are one package.
- Does every acceptance criterion of the brief or PRD appear in some package?
- Do the first packages produce something that runs end to end?
- Is each `risk` label right? Read the code the package touches; a package that
  changes a schema and says `risk: none` is the finding that matters most.
- Do the `reads` point at sections that exist and that actually bind the package?
- Is a `depends` missing? Packages with none between them may be built at the same
  time. Look for one that needs another's result, or that changes a contract, schema
  or migration sequence another builds or tests against. Touching the same files is
  not a dependency.
- Is anything still undecided hiding in a package?

## Verdict

```
VERDICT: PASS | PASS WITH FIXES | FAIL
REVIEWED: <path> at <commit>
BY: <model / harness / session>

1. <where> — <what is wrong> — <what it would cause> — <the fix> — breaks: <what>
2. …

NOT CHECKED: <anything you could not verify, and why>
```

- `PASS`: work may rely on it.
- `PASS WITH FIXES`: the author applies the listed fixes; no second review.
- `FAIL`: at least one finding would cause wrong work. Fix, then review again.

Rank findings by consequence and stop at the ones that change an action. Do not pad
the list with style remarks; they hide the finding that matters.

Each finding names what it breaks: an acceptance criterion or requirement, a decision
in force, an invariant, or a consumer of a contract. A finding that breaks none of
them says `breaks: beyond the brief`.

## After the review

- The author fixes the document itself. Findings are not appended to it as a log.
- Judge each finding against the brief yourself, whatever the reviewer wrote. Fix what
  breaks something. A finding beyond the brief is not fixed by adding to the document:
  where the brief's non-goals, an acceptance criterion or a decision already answer
  it, leave it out and say why in your reply; otherwise it is a question of scope for
  the owner. A fix that adds a mechanism the brief does not ask for is a change of
  scope.
- On a pass, set `review: PASS by <reviewer> at <commit>` in the frontmatter. The
  status changes to `active` when the owner accepts, or on the pass alone where the
  project's rule says so.
- Two failed rounds on the same document mean the disagreement is about scope or
  approach, not wording. Take it to the owner as a decision.
- A review that was skipped is recorded as skipped, with the reason. It is never
  recorded as passed.
