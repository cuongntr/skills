# Trackers

The plan in the repository holds what each work package is and what it depends on. The
tracker holds only whether it is done, who has it, and the evidence. That split is what
lets a project use beads, Jira, Plane, something else, or nothing. Which one a project
uses is stated in its `AGENTS.md`; when that says nothing, ask once and record the
answer there.

## What a tracker must be able to do

| Operation | Used for |
|---|---|
| create an item with a title and a body | publishing a work package |
| find an item by text in its title | locating `FEAT-NNN/WP-NNN` |
| set a status | `todo`, `doing`, `review`, `done`, `blocked` |
| add a comment | recording evidence |

Dependency links, labels, epics and "ready" queries are conveniences. Use them where the
tracker has them, generated from the plan; never rely on them as the source. What is
ready is always computable from the plan plus the statuses:

```
python3 scripts/work_items.py ready <plan.md> --status-json <statuses.json>
```

`<statuses.json>` is `{"WP-001": "done", "WP-002": "doing"}`, written from what the
tracker reports. Without it the script reads `work-items.md`, and stops if there is
none: it never assumes that nothing has been started.

## One work package, one item

`python3 scripts/work_items.py export <plan.md> --json` prints the items to create.
Each has:

- `key`: `FEAT-012/WP-003`. It is in the title, so any tracker can find it.
- `title`, `body`: a pointer, not a copy. The body names the outcome, the acceptance,
  the plan section and what to read. The detail stays in the plan.
- `depends`, `labels`: for trackers that support them.

Publishing is idempotent: before creating, look the key up; create only what is
missing. When the plan changes, update the title or body of the affected items and add
the new ones. Never keep a second description of the work in the tracker that can
drift from the plan.

A package that an approved change drops is removed from the plan, and its item is
closed with the note `dropped by CHG-NNN`.

## Work that is not in a plan

Follow-ups, defects found on the way and direct requests are work items too.

- With a tracker: create an item there. It has no `WP` key; put the feature in the
  title when it belongs to one, and say in the body what is wrong and how it will be
  known to be fixed.
- With no tracker: if it belongs to a feature still open, add a work package to that
  plan and run `init` again. Otherwise add a line under "Unscheduled" in
  `docs/roadmap.md`.

## Status mapping

| Here | Means | Typical tracker state |
|---|---|---|
| `todo` | not started | open, to do, backlog |
| `doing` | someone is implementing it | in progress |
| `review` | handed back, waiting for the independent check or acceptance | in review |
| `done` | accepted, evidence recorded | closed, done |
| `blocked` | cannot proceed; the comment says why and who must act | blocked |

## No tracker: `work-items.md`

For a small project. Status lives in `work-items.md` beside the plan and is changed only
through the script, which refuses to start a package whose dependencies are open and
refuses to close one without evidence.

```
python3 scripts/work_items.py init   docs/features/FEAT-001-x/plan.md
python3 scripts/work_items.py ready  docs/features/FEAT-001-x/plan.md
python3 scripts/work_items.py set    docs/features/FEAT-001-x/plan.md WP-001 doing
python3 scripts/work_items.py log    docs/features/FEAT-001-x/plan.md WP-001 --file block.txt
python3 scripts/work_items.py set    docs/features/FEAT-001-x/plan.md WP-001 done \
        --evidence "commit 4f2a9c1; scoped: cargo test -p mail pass; AC-001 pass"
```

A row in `work-items.md` is one line of at most 300 characters: commit, tree,
verification, check verdict. The full blocks from `delivering-work`'s
`templates/evidence.md` (handing back, every check round, every block) are appended
with `log` to `work-items-log.md` beside it. That file is what a tracker's comments
would be. `log` refuses a `SEND BACK` or a block without a `CAUSE`, and says when a
package has been sent back twice. `status` counts the times each package was sent back
and the causes, which closing a feature reports.

When more than one implementer works at a time, whoever hands out the items is the
only one to run `set`, in the checkout of the branch everyone integrates into, and
sets `doing` when handing an item out. A status written on a side branch reserves
nothing: the others do not see it until it merges.

## beads (`br`)

```
# one epic per feature (optional, gives progress per feature)
br create "FEAT-012 — <feature name>" -t epic -l "feature:FEAT-012"

# one item per work package; body from the export, written to a file first
br create "FEAT-012/WP-003 — <title>" -t task --parent <epic-id> \
   -l "feature:FEAT-012,risk:contract" --description-file /tmp/wp-003.txt

# links generated from the plan's `depends`
br dep add <wp-003-id> <wp-001-id>

br list --title-contains "FEAT-012/WP-003" --json     # find by key
br ready -l feature:FEAT-012 --json                    # ready, by br's own links
br update <id> --claim --actor <your-name>             # doing; refused when another actor holds it
br update <id> --add-label review                      # review (status stays in_progress)
br update <id> -s blocked                              # blocked; say why in a comment
br comments add <id> "<evidence block>"                # evidence
br close <id> -r "<one line: commit, what was verified>"
```

Without `--actor`, every agent run by one OS user is the same actor and the claim
refuses nothing. `-s in_progress` never refuses.

Flags differ between `br` versions and between `br` and `bd`; confirm with
`<tool> <command> --help` once per project and note any difference in `AGENTS.md`.

## Jira, Plane and others

Use the project's own tracker skill or CLI for the calls. Map as follows:

| Here | Jira | Plane |
|---|---|---|
| feature | epic, or a label | module, or a label |
| work package | issue with the key at the start of the summary | work item with the key at the start of the name |
| body | description | description |
| status | workflow status | state |
| evidence | comment | comment |
| `depends` | "is blocked by" link, if the integration can create links | relation, if available |

If the integration cannot create links, skip them: readiness comes from the plan.
Declare the tracker's key prefix under `ignore_prefixes` in `.docs-conventions.json`,
or the lint will read `PROJ-123` in a document as an unregistered identifier. An
implementer does not need tracker access at all; whoever dispatches the work reads the
item and passes on the key, and records the evidence that comes back.
