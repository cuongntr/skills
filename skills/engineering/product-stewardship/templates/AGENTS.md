# AGENTS.md

<!-- Budget: 8 KB. Every session loads this file. No status, no history, no lessons log. -->

## What this repository is

<!-- Three lines: the product, its users, the state of the code (language, layout). -->

## Commands

| To | Run |
|---|---|
| build | `…` |
| run the checks for what you touched | `…` |
| run the full verification | `…` |
| check the docs | `python3 <skills>/product-stewardship/scripts/docs_lint.py .` |

`<skills>` is the folder the skills are installed in. Run their scripts from there; a copy
in this repository falls behind them.

## Work items

<!-- One line: the tracker and where it is (beads in this repository, Jira project X,
     Plane project Y), or "none: status is in work-items.md beside each plan". -->

## What to read

| When you are about to | Open |
|---|---|
| do anything for the first time here | `docs/product/prd.md` §1–4, `docs/product/glossary.md` |
| change structure or a boundary | `docs/architecture/overview.md`, `docs/invariants.md`, `docs/decisions.md` |
| work on a feature | that feature's folder under `docs/features/` |
| look for what is true now | the living docs; a document with `status: archived` is history |

## Rules

<!-- Only rules no other document or check can carry. Each one names what to do, and why
     in a clause. If a check can enforce it, write the check instead. -->

- Documents follow the conventions (frontmatter, identifiers, one home per fact).
- When a document and the code disagree, stop and report it; do not guess which is right.
