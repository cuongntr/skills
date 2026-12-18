# Conventions

One set of names, one place for each kind of fact. A project may deviate, but only by
saying so in its `AGENTS.md`; then what it says there wins.

Agents start every session with no memory, so the repository is the only memory the
work has. These conventions exist so that any agent, on any harness, reads the same
thing from the same place and can tell current truth from history.

## Where each kind of fact lives

| Kind of fact | Home | Never in |
|---|---|---|
| Why the product exists, for whom, what it will not do | `docs/product/prd.md` | feature docs |
| What a term means | `docs/product/glossary.md` | anywhere else, re-explained |
| How the system is built now | `docs/architecture/` | feature designs after they close |
| A rule that must always hold | a test or check; listed in `docs/invariants.md` | prose alone |
| A decision in force, and why | `docs/decisions.md` | feature docs, `AGENTS.md` |
| The order of future work | `docs/roadmap.md` | `AGENTS.md` |
| What one change is for and how it is built | `docs/features/FEAT-NNN-slug/` | the living docs, until it closes |
| Whether a piece of work is done | the tracker | plans, designs, `AGENTS.md` |
| What changed and when | git | revision-history tables |
| How to work in this repository | `AGENTS.md` | scattered notes |

When a fact is needed in a second place, link to its home. A copy will disagree with
the original within weeks.

## Layout

```
AGENTS.md                       always loaded; at most 8 KB
docs/
  product/prd.md                intent, goals, non-goals, product-wide requirements
  product/glossary.md           one term per concept
  architecture/overview.md      current structure and boundaries (add topic files sparingly)
  invariants.md                 rules that always hold, each with the check that enforces it
  decisions.md                  the register of decisions in force
  decisions/D-NNN-slug.md       long form, only when one row cannot carry the reasoning
  roadmap.md                    phases and the order of features
  research/<slug>.md            spikes and investigations: dated evidence, not truth
  features/FEAT-NNN-slug/
    brief.md | prd.md           one of the two
    design.md                   only when the risk calls for it
    plan.md                     the work packages; one is enough
    changes/CHG-NNN-slug.md     owner-approved changes of scope or design
    work-items.md               only when the project has no tracker
    work-items-log.md           its evidence and check blocks, appended by the script
```

Create a file when there is something to put in it. An empty or template-filled file
is worse than no file: it tells the next agent that a question was answered.

## Frontmatter

Every file under `docs/` starts with:

```yaml
---
type: design            # see the types below
status: draft           # draft | active | archived
owner: <person or team who decides>
summary: <one sentence: what this is and why it exists>
feature: FEAT-012       # only inside docs/features/
review: PASS by <reviewer> at <commit>   # optional; set by an independent review
---
```

- `summary` is what an agent reads to decide whether to open the file. Write it for
  that reader.
- Types: `product`, `glossary`, `architecture`, `invariants`, `decisions`, `decision`,
  `roadmap`, `research`, `brief`, `prd`, `design`, `plan`, `change`, `work-items`.
  A project may add its own.
- No dates, authors or revision history. Git has them and cannot drift.

## Status

| Status | Meaning | Who sets it |
|---|---|---|
| `draft` | Being written or under review. Not a basis for work. | the author |
| `active` | In force. Work may rely on it. | the owner, or an independent review where the owner has delegated that |
| `archived` | No longer in force. Kept only as history. | whoever closes or replaces it |

Two kinds of file are `active` without anyone accepting them, because there is nothing
to accept: the decision register (its unaccepted rows wait under "Proposed"), and a
research note once its result is recorded (it is evidence, not a rule). Every other
document starts as `draft`.

Three values for every document type. A reader who finds `archived` stops reading
unless they came for history. Search results under `docs/features/` for a closed
feature are history; the living docs hold what is true now. An archived document is
never rewritten to fit these conventions.

## Identifiers

Three digits, never renumbered, never reused. The scope column says where a number is
unique.

| ID | Means | Scope | Defined in |
|---|---|---|---|
| `FEAT-NNN` | a feature or significant change | project | its folder name |
| `G-NNN` | a product goal with its evidence | project | `docs/product/prd.md` |
| `REQ-NNN` | a requirement (functional or quality) | project when defined in the product PRD; feature otherwise | product PRD, or a feature's brief/PRD |
| `AC-NNN` | an acceptance criterion: a check that can pass or fail | feature | next to the requirement it proves |
| `Q-NNN` | an open question that needs someone's answer | project when raised in the product PRD; otherwise the feature, or the document that raises it | that document |
| `D-NNN` | a decision in force | project | `docs/decisions.md` only |
| `INV-NNN` | an invariant | project | `docs/invariants.md` only |
| `RISK-NNN` | a risk with its response | feature | design or plan |
| `WP-NNN` | a work package | feature | `plan.md` |
| `CHG-NNN` | an owner-approved change after acceptance | feature | `changes/` |

Rules:

- **Take the next number above the highest ever used in that scope.** A deleted row
  does not free its number. When rows may have been deleted, find the highest in
  history: `git log -p -- <file> | grep -o 'D-[0-9]*' | sort -u | tail -1`.
- **A number exists once its home holds it.** A proposed decision gets its row, and so
  its number, under "Proposed" at once. An invariant or a product requirement that a
  feature will add is written in words until its row is in `docs/invariants.md` or the
  product PRD; do not write `INV-004` for a row that is not there yet. Cite only
  identifiers that are defined.
- **A feature numbers its `REQ` and `Q` from 101.** The numbers below belong to
  `docs/product/`, so a bare `REQ-003` inside a feature folder can only mean the
  product's.
- **No other prefixes.** A list that only needs local order uses plain numbers
  ("driver 3", "step 2"). Inventing `X-01` for one document makes it look like a shared
  identifier and collides with the next document that does the same.
- **One meaning per prefix.** A requirement is `REQ`, a risk is `RISK`, a decision is
  `D`. Do not shorten `REQ` to `R`.
- **Cite across features with the feature in front:** `FEAT-012/REQ-103`. Inside the
  feature's own folder the bare ID is enough. Project-scoped IDs (`G`, `D`, `INV`,
  product-PRD `REQ`) are always bare.
- **A question that gets answered stops being a `Q`.** If the answer is a decision,
  it becomes a `D` row and the question is removed. Questions that outlive their
  document become work items in the tracker.
- **Fixed tokens are English.** Frontmatter keys, status values and ID prefixes are
  the same in every project. Headings and prose follow the project's language.

## Work packages

A work package is the unit of the plan and the unit of tracking. One work package is
one work item. It must be an *execution atom*:

| Criterion | Meaning |
|---|---|
| One outcome | one observable result, or several on one screen, command or module; their tests and docs travel with them |
| Attributable verification | checks whose failure can be blamed on this change alone |
| A way back | a revert, a switch, or a named irreversible point with its decision |
| Known enough | no open decision could change how it is built |

Do not split by file, layer, line count or number of acceptance criteria. Every
package pays a full verification, a merge and the review its risk calls for. Changes
to one screen, command or module are one package, however many items the request
lists, and it takes the risk of its riskiest part. Split only where that buys
something:

- parts in different places differ in risk, such as a contract and its first
  consumer, or a schema change and its backfill;
- another package needs one part before the other can be done.

Write each package in `plan.md` with these exact field names, so tools can read it:

```markdown
### WP-003 — Refuse an overlapping lease

- outcome: a second writable dispatch into a held scope is refused with the path named
- acceptance: AC-007, AC-008
- reads: design.md#leases, D-004
- depends: WP-001, WP-002
- risk: contract
```

- `outcome`: one sentence, observable from outside the code.
- `acceptance`: `AC` ids, or one concrete check when the feature has no AC list.
- `reads`: what the implementer must open besides the code. Sections, not whole files.
- `depends`: `WP` ids, or `none`. This is the only place dependencies are written;
  the tracker's links, if it has them, are generated from it. Packages with no
  dependency between them may be built at the same time.
- `risk`: `none`, or any of `schema`, `data`, `contract`, `auth`, `integration`,
  `irreversible`. It sets how much verification and review the package gets.

The plan holds what to do and in what order. The tracker holds whether it is done. A
plan never carries status marks.

## Existing repositories

An existing repository keeps the identifiers and the status words it already has: its
tracker, its commits and its code cite them. Apply this document to new work.

## Checking the documents

When asked to check the documents, measure and read them; do not answer from what you
remember writing.

- `wc -c AGENTS.md`: at most 8,192 bytes.
- The frontmatter of every file under `docs/`: `type`, `status`, `owner` and `summary` are
  all there and filled in. `grep -L '^owner:' -r docs --include='*.md'` lists the files
  that lack a key.
- Every identifier a document cites has its row in its home, and no number is defined
  twice.

Say what you checked and what failed. A document that predates these conventions is
reported, not rewritten.

## Running the script

`work_items.py` is in the `scripts/` folder of `shaping-work` and of `delivering-work`,
next to each skill's `SKILL.md`; the paths it takes are the project's. Run it from
there, with the root of the project's repository as the working directory. Do not copy
it into the project: a copy falls behind the skill's text, and nothing tells the next
agent that it has. `AGENTS.md` names the script by its skill, as
`python3 <skills>/delivering-work/scripts/work_items.py`, where `<skills>` is the folder
the skills are installed in; a path that exists on one machine only does not belong in
the repository.
