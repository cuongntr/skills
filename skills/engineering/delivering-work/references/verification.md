# Verification

Checks are how a repository tells an agent it is wrong, so they are worth their cost.
But a full suite run two or three times per work item, on a suite that grows every
week, turns into most of the item's elapsed time. Run the right check at the right
point, once.

## The tiers

| Tier | What runs | When |
|---|---|---|
| Scoped | tests of the packages or modules you touched; lint and type checks on changed files | during the work, as often as useful; always before handing back |
| Full | the project's complete verification command, including integration tests | once per tree, by whoever records it, when the package's risk calls for it |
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

- nothing later runs the full verification (no integration pipeline, no gate before
  merge): then full, once, for every item;
- your change touched something the package did not predict (a shared type, a
  migration, a build file): treat it as the risk it now is, and say so in the evidence;
- scoped checks cannot see the outcome (it only shows end to end).

Never lower it below the table. A full run that a later step makes on the same tree
counts: when the project's gate before merge or the integration branch runs the full
command on the tree you hand back, hand back on scoped checks plus what the risk adds
(the migration applied twice, the tests that must be refused), and leave the full run
to that step. Say so on the `VERIFIED` line.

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

## How many tests

Every test runs on every full verification, for as long as the project lives, so each
one must earn its place.

- One test per acceptance criterion, at the cheapest layer that can see the criterion
  fail: the function for a computation, the page, the API or the command for what a
  user or a consumer sees. Add a case only for a boundary or an input the criterion
  names, or for an invariant the change could break.
- Test a behaviour at one layer. A page test that shows the right items needs no query
  test of the same items, and the reverse.

## Do not run the same thing twice

A verification result belongs to a tree, not to a moment. Record it with:

```
git rev-parse HEAD^{tree}
```

- The checker and whoever accepts compare the tree hash. If it matches the recorded
  result, they do not rerun; they run only what was not run.
- The checker does not run the full command: its result is recorded for the tree, or
  still to come from a later step such as the gate before merge. The checker's own
  experiments (a mutant, the migration on a copy) run the scoped tests.
- A fix after review changes the tree. Rerun the scoped checks for what the fix
  touched; rerun full only if the fix touches what made the package risky.
- A cleanup pass that changes no behaviour gets scoped checks, not a second full run.
- The full tier runs once per tree, as the project's own full command. A partial copy
  of it (every test but the slow ones, every test without the build) costs most of a
  full run and counts as neither tier: do not run one.
- When you hand an item to another agent, give it the item and this skill. Do not add
  a rule to run the whole suite when a later step of yours runs it anyway. If a past
  item failed the full run on a test nobody ran, the fix is in how scoped checks are
  chosen, not a second full run.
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
