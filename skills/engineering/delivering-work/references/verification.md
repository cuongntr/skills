# Verification

Checks are how a repository tells an agent it is wrong, so they are worth their cost.
But a full suite run two or three times per work item, on a suite that grows every
week, turns into most of the item's elapsed time. Run the right check at the right
point, once.

## The tiers

| Tier | What runs | When |
|---|---|---|
| Scoped | tests of the packages or modules you touched; lint and type checks on changed files | during the work, as often as useful; always before handing back |
| Full | the project's complete verification command, including integration tests | once before handing back, when the package's risk calls for it |
| Integration | the pipeline on the merged or merge-candidate result | on integration; it is the authority |

The project names its commands in `AGENTS.md`. If it names only one command, that is
the full tier, and scoped means the subset of it that covers your change (one package's
tests, one test file).

## Which tier a work package gets

From the `risk` field of the package:

| Risk | Before handing back | Independent check |
|---|---|---|
| `none` | scoped | optional |
| `integration` | full | optional |
| `contract` | full, including the consumers' checks | required |
| `schema`, `data` | full, including the migration applied to a realistic copy and applied twice | required |
| `auth` | full, including the tests that must be refused | required |
| `irreversible` | full, plus a rehearsal of the irreversible step or the owner's recorded decision not to rehearse | required |

Raise the tier when:

- the project has no integration pipeline: then full, once, for every item, because
  nothing later will catch it;
- your change touched something the package did not predict (a shared type, a
  migration, a build file): treat it as the risk it now is, and say so in the evidence;
- scoped checks cannot see the outcome (it only shows end to end).

Never lower it below the table.

## What counts as evidence

A passing test is evidence only if it could have failed. Every test written or changed
for an acceptance criterion is **seen failing** once: run it before the change that
makes it pass, or with that change reverted, and watch it fail for the reason the
criterion names. Record how on the criterion's `seen failing:` line of the evidence
block. A test that has never failed has not shown that it can: one whose expected value
is recomputed the way the code computes it, or that checks a call on a mock of the
project's own code instead of the outcome the criterion names, passes whatever the code
does.

A criterion whose test has not been seen failing is not covered. Whoever checks or
accepts sends the item back with cause `code-error`.

## Do not run the same thing twice

A verification result belongs to a tree, not to a moment. Record it with:

```
git rev-parse HEAD^{tree}
```

- The checker and whoever accepts compare the tree hash. If it matches the recorded
  result, they do not rerun; they run only what was not run.
- A fix after review changes the tree. Rerun the scoped checks for what the fix
  touched; rerun full only if the fix touches what made the package risky.
- A cleanup pass that changes no behaviour gets scoped checks, not a second full run.
- Do not block on the pipeline. Start the next ready item while it runs; return only
  if it fails.
- Another item integrated before yours changes the tree yours merges into. With an
  integration pipeline, rerun nothing for that. A conflict resolved by hand is a fix
  after review. With no pipeline, the merged tree has no recorded result: run the full
  verification on it once and record that tree. Bring the branch up to date before the
  verification you hand back, so this is rare.

## When a check fails

- A failure in what you touched is yours: fix it.
- A failure elsewhere that also fails without your change is not yours: record it with
  the proof (the same check on the base commit), open a work item, and continue. Do
  not fix unrelated failures inside this item, and do not hide them.
- A check that passes and fails without a code change is `environment`. Record it; a
  flaky check trains everyone to ignore red.
- Never weaken, skip or delete a check to get to green. If a check is wrong, that is a
  finding for whoever accepts the work.

## When the full tier gets slow

The duration of the full verification is a number the project should watch. When it
passes the point where people start skipping it, speeding it up (parallel tests,
caching, a faster test database, splitting slow suites) is a work item of its own, and
usually worth more than the feature next in line.
