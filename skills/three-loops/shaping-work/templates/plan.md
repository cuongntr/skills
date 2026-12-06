---
type: plan
status: draft
owner: <who accepts this>
summary: <one sentence: what this plan delivers and in how many work packages>
feature: FEAT-NNN
---

# FEAT-NNN — <name> — Plan

<!-- Says in what order, as work packages. Links to the brief and design; repeats
     neither. Carries no status: whether a package is done lives in the tracker. -->

## Scope locked

**Delivers:** <the requirements or acceptance criteria this plan covers>

**Does not deliver:** <what is left for a later plan, so nobody adds it here>

## Work packages

<!-- One package = one work item = one execution atom. Field names are fixed; tools
     read them. `depends` is the only place dependencies are written. -->

### WP-001 — <title>

- outcome: <one sentence, observable from outside the code>
- acceptance: AC-001
- reads: design.md#<section>, D-NNN
- depends: none
- risk: none

### WP-002 — <title>

- outcome:
- acceptance:
- reads:
- depends: WP-001
- risk: contract

## Risks

<!-- Only risks to delivery that the design does not already carry. -->

| ID | Risk | Response |
|---|---|---|
