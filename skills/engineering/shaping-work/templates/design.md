---
type: design
status: draft
owner: <who accepts this>
summary: <one sentence: the approach, and the one choice that matters most>
feature: FEAT-NNN
---

# FEAT-NNN — <name> — Design

<!-- Says how, where being wrong is expensive. Links to the brief or PRD for what and why.
     As long as its decisions, contracts and risks need; delete every heading that has
     nothing to say. -->

## Decisions needed from the owner

<!-- Each choice here that is expensive to reverse: the options, the recommendation,
     what it costs to change later. Each has a row under "Proposed" in docs/decisions.md
     from now; the owner moves it to "In force" on accepting this design. Only direction
     and structure belong here: a choice local to this feature goes under Approach, as
     chosen. One item per decision, and none that accepts the others together. -->

## Boundaries

<!-- What this change owns, what it touches but does not own, what it leaves alone. -->

## Approach

<!-- The structure of the solution and why this one. Name the alternative you rejected
     and the reason. Where a spike settled a question, link the note. -->

## Contracts

<!-- Every interface, schema, file format or tool that changes: before, after, who
     consumes it, what stays compatible, and the check that proves it. Link to the
     schema or type; do not restate it. -->

## Risks

| ID | Risk | Response |
|---|---|---|
| RISK-001 | … | <what we do about it, not a restatement> |

## Verification

<!-- How this will be shown to work: which checks exist, which must be written, which
     invariant (INV-NNN) it must keep. -->

## What changes in the living docs

<!-- The sentences that must be true in the architecture overview, invariants,
     glossary or decision register once this ships. This is the list the feature is
     closed against. Write a new invariant or product requirement as a sentence, with
     no number: it gets its number when its row is written at closing. -->

<!-- Add a section only when its trigger applies:
     Data model and migration   — persisted data changes
     Security                   — a trust boundary, credential or permission changes
     Rollout and rollback       — the change is phased, coordinated or irreversible
     Performance                — there is a number to meet
     Flow                       — the interaction between parts is not obvious -->

## Open questions

| ID | Question | Who answers | Blocks |
|---|---|---|---|
