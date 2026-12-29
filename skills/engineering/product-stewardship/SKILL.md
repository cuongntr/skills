---
name: product-stewardship
description: Set up and maintain the durable product layer of a repository that agents build over a long time - the product PRD (intent, goals, non-goals), glossary, architecture overview, invariants, decision register, roadmap and a small AGENTS.md. Use when starting a new product or repository, when taking over an existing repository to keep developing it, when asked to set up, restructure or clean up project docs or AGENTS.md, to record or revisit a decision, to check whether the product is still on course, to run a direction or context-health review, or to fold back into the living docs a feature that was closed without it.
---

# Product Stewardship

Agents start every session with no memory, and each one optimises the task in front of
it. Over months, a product built this way drifts unless something holds the whole. That
something is a small set of living documents and checks in the repository. This skill
keeps that set true, small and owned.

It is the slowest of three loops:

| Loop | Rhythm | Skill | Holds |
|---|---|---|---|
| Product | weeks | this one | intent, vocabulary, architecture, invariants, decisions, order of work |
| Feature | days | `shaping-work` | brief, design, plan for one change |
| Task | hours | `delivering-work` | code, tests, evidence for one work item |

A feature is a transaction against the product layer: it reads the living docs at the
start and must leave them true at the end.

Names, identifiers, frontmatter and file locations are in
[references/conventions.md](references/conventions.md). Read it before creating or
moving any document.

## The living set

| File | Holds | Decided by |
|---|---|---|
| `docs/product/prd.md` | who it is for, the problem, principles, goals with evidence (`G-NNN`), non-goals, product-wide requirements, phases | the owner |
| `docs/product/glossary.md` | one term per concept, with the words not to use | the owner |
| `docs/architecture/overview.md` | the structure as it is now: parts, boundaries, what each part owns | the owner, on proposal |
| `docs/invariants.md` | rules that must always hold (`INV-NNN`) and the check that enforces each | the owner, on proposal |
| `docs/decisions.md` | decisions in force (`D-NNN`), one row each | the owner |
| `docs/roadmap.md` | phases, the order of features, what each waits on | the owner |
| `AGENTS.md` | how to work here: commands, the reading route, hard rules | the owner, on proposal |

Templates are in [templates/](templates/). Start from them; delete what does not apply.

"On proposal" is for a change the owner has not yet seen. Folding back a feature writes
what its accepted design listed without one; what the feature built beyond that list
follows [references/closing.md](references/closing.md).

## Rules for this layer

**Keep it small enough to stay true.** A living document nobody updates is worse than
none, because agents cannot tell stale from current. Prefer one overview to ten topic
files written before the code exists; add a topic file when the overview section for it
outgrows a screen and someone will maintain it.

**Push every rule down to the most executable form it can take.** An invariant becomes
a test or an architecture check. A contract becomes a schema or a type. A naming rule
becomes a lint. What a check enforces, no agent needs to remember; the docs then hold
only what code cannot say: why, for whom, what not to build, and which trade-off was
taken. An invariant with no check is listed as `not enforced yet`, so the gap is visible.

**One fact, one home.** Link, never copy. The table of homes is in the conventions.

**The owner decides direction; agents decide the reversible and local.**

| Class | Examples | Who decides | Recorded |
|---|---|---|---|
| Direction | goals, non-goals, who the product is for, phase order | owner | product PRD, roadmap |
| Structure | language, storage, a public contract, a boundary between parts, anything expensive to reverse | owner, on a written proposal | `docs/decisions.md` |
| Local | naming inside a module, an algorithm, a library call | the implementing agent | the code and its commit |

Local choices do not go in the register. A register that grows by dozens of rows a week
is recording implementation, and the decisions that matter get lost in it.

**History is git.** No revision tables, no dated status paragraphs. When a decision is
replaced, the row is replaced; `git log -S"D-012"` finds the old one.

## Starting a product

1. **Product PRD first**, from [templates/product-prd.md](templates/product-prd.md). It
   opens with the decisions the owner must make, because the owner's attention is the
   scarcest thing in the project. It stays `draft` until the owner accepts it.
2. **Glossary** as soon as two words compete for one thing. Agents pick up whichever
   word they read last; a term table stops the drift before it reaches code.
3. **Qualify what could sink the product** before designing around it: run a spike
   (see `shaping-work`) for any structural choice whose answer is unknown, and record
   the result as a decision.
4. **Decisions** go in the register from the first one. A choice that needs more than
   a row gets a long-form file from [templates/decision.md](templates/decision.md).
5. **`AGENTS.md`** from [templates/AGENTS.md](templates/AGENTS.md), within its budget.
   It names the tracker the project uses, or says that there is none.
6. **Architecture overview and invariants** once there is a structure to describe.
   Writing them before then is speculation that will be read as fact.
7. **Roadmap** when there is more than one phase or feature to order.

## Taking over a repository

A repository that already has documents, a tracker or a history is taken over, not
started. Read [references/adopting.md](references/adopting.md) before changing anything:
it keeps working what already points into the repository, and orders the steps above for
a product that exists.

## AGENTS.md

Every session of every agent loads it, so every byte is paid for on every task. Budget:
8 KB. It holds:

- what this repository is, in three lines;
- the commands to build, test and verify, one line each;
- a reading route: for each kind of task, which documents to open;
- hard rules that no document elsewhere can carry.

It does not hold project status, history, lessons from past tasks, or explanations of
how a command works inside. Status belongs in the tracker. A lesson
belongs where the mistake can be prevented: a check, an invariant, the glossary, or the
relevant living document.

## Recording a decision

Add a row to `docs/decisions.md`: the decision in one sentence, the reason in one
sentence, what it replaces if anything. The register is the only place a `D` number is
given. Write a long-form file only when the options and their trade-offs must be kept.

A proposal gets its number and a row under "Proposed" as soon as it is written down,
whether in a design, a spike or on its own, and its long-form file stays `draft`. Only
the owner moves it to "In force" and sets the file `active`. Work must not rely on a
proposal. A decision reached by answering an open question removes that question from
the document that raised it.

A decision that replaces another takes a new number. The old row is removed, and the
new row says in words what it replaced. A rejected proposal's row is removed too. In
both cases a long-form file is set to `archived`, not deleted, and its number is never
used again.

## Folding a feature back

A feature is not closed when its last work item is. It is closed when the living set
describes the product as it now is, in the product's own words, with what the feature
made false deleted, and the feature's own documents set to `archived`. The steps are in
[references/closing.md](references/closing.md), the same file `delivering-work` follows
when it closes a feature.

When asked to fold back a feature that was closed without this, follow those steps.
Deleting is part of the job. If the living set only ever grows, it stops being read.

## Direction review

Run it when a phase ends, after every few features, or when the owner asks whether the
product is still on course. The procedure is in
[references/direction-review.md](references/direction-review.md). It answers four
questions with evidence: are we building what the PRD says, is the structure still the
right one, do the living docs still tell the truth, and can a fresh agent work from
them.
