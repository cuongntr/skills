# Workspace protocol — <repository name>

This file states what **this repository** does differently. It wins wherever it speaks;
the room's default protocol holds wherever it is silent. It does not restate the role
contract, and it does not track current work.

Delete every heading below that this repository has nothing to say about. An empty
section is worse than a missing one: it invites filler.

## Verification

State the exact command, copied from where it is defined, not described:

- The gate is `<command>`, defined in `<path>`. Run it whole; a candidate whose gate was
  not run is not a candidate.
- `<any second gate and when it applies — e.g. integration tests only for changes under
  a named path>`

## Topology

Only if this repository's work does not match the default shape:

- `<e.g. Changes here normally touch one package, so one writable Peer is the default
  even for large-sounding requests.>`
- `<e.g. Schema changes and application changes are separate scopes and never go to the
  same Peer in one assignment.>`

## Write scopes and boundaries

- Generated: `<paths>` are produced by `<command>`; edit the source, never the output.
- Off limits without explicit authorisation: `<paths — migrations, lockfiles, vendored
  trees, published contracts>`

## Review

Only if this repository's rhythm differs from the default:

- `<e.g. Changes under <path> require an independent read-only review before
  integration, because <reason grounded in what happened before>.>`

## Escalation

- `<Irreversible or externally visible actions in this repository — deploys,
  migrations, publishes — and what must happen before them.>`

## Anti-patterns seen here

Each entry names a real failure, not a general worry:

- `<What went wrong, the mechanism, and the rule that prevents a repeat.>`

## Sources

Referenced, not copied:

- `<AGENTS.md, ADRs, runbooks — paths only>`
