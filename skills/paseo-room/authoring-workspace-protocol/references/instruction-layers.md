# The three instruction layers

Agent instructions separate by **lifetime**, not by topic. Mixing them is the most
common cause of a protocol that reads well and changes nothing.

| Layer | Lifetime | Holds | Never holds |
|---|---|---|---|
| Role profile / contract | durable, across repositories | identity, authority, invariants, anti-pattern guards | tactics specific to one repository |
| **Workspace protocol** | durable, **one repository** | topology per task class, verification, review rhythm, escalation routes, project anti-patterns | details of one task |
| Task brief | one assignment | objective, scope, exclusions, authority, verification, handoff | the organisation manual |

The separation is the point. An implementer that must first decide which rules apply to
its task follows none of them well.

## Two rules that follow

**Lead reads the protocol; Lead quotes from it.** A constraint that matters for one
assignment goes into that assignment's brief. The protocol is not delivered to every
implementer verbatim as a substitute for briefing them.

**It does not belong in the file every agent already reads by default.** Putting the
protocol into `AGENTS.md` or a root `CLAUDE.md` broadcasts the whole manual to seats
that were deliberately given part of it. Keep it at its own path and route to it.

## Why the protocol cannot carry authority

Authority statements — who accepts work, who owns a write scope, what escalates to a
human — are enforced by the runtime's own configuration: which tools a seat receives,
which permission mode it launches under, whether it can spawn anything. A protocol
sentence asserting the same thing has no enforcement behind it. When the two disagree,
configuration wins silently and the protocol becomes a lie that reads as policy.

So the protocol states workflow that configuration cannot express — which command
proves a change, when review is worth its cost, what this project has broken before —
and leaves authority to the layer that is actually enforced.

## Reading a protocol you did not write

Ask of each statement: which layer is this, and would an agent act differently without
it? Statements that fail both are the ones to cut first, and there are usually many.
