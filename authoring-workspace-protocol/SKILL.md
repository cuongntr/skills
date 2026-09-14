---
name: authoring-workspace-protocol
description: Write or revise a repository's docs/WORKSPACE_PROTOCOL.md as a delta over the room's default protocol, keeping it in the workspace instruction layer. Use when a user asks to create, fix, shorten, or review a WORKSPACE_PROTOCOL for a project, mentions WORKSPACE_PROTOCAL, or asks how a special project should override the default agent workflow rules.
---

# Authoring a Workspace Protocol

A workspace protocol is one of three instruction layers. Read
[references/instruction-layers.md](references/instruction-layers.md) before writing
anything; most bad protocols are bad because they hold the wrong layer, not because
they are badly written.

The job is almost never "write a protocol". A default is already in force. The job is
to write **only what this repository does differently**, and to keep it short enough
that a Lead can quote a rule into a brief instead of broadcasting the file.

## The delta rule

A repository file does not replace the default. It **wins wherever it speaks**, and the
default holds wherever it is silent. Two consequences:

- Restating a default rule is pure cost. It cannot change behaviour, and it makes the
  file long enough that seats skim it.
- Removing a default rule requires saying so out loud. Silence keeps the default;
  "this repository does not require independent review" is a statement, absence is not.

## Hard limits

No workspace protocol may weaken the role contract. It cannot give Peer orchestration,
give Supervisor or Peer technical acceptance, permit more than one writable Peer, or
move a Human-owned decision to an agent. A draft that needs one of these is not a
protocol problem — stop and raise it as a contract change.

## Procedure

### 1. Read the baseline

You cannot write a delta without the text it modifies. In order of preference: the
room's generated copy (`~/.paseo-room/room/WORKSPACE_PROTOCOL.md`), a seat's rendered
role document, or the project's existing protocol. If none exists, say so — then the
file is a first protocol, not a delta, and it still holds only workspace-layer content.

Find the canonical protocol before creating one. Recognise the legacy misspelling
`WORKSPACE_PROTOCAL.md`; never auto-rename it and never create a rival beside it.

### 2. Derive rules from evidence, not from an interview

Every statement must trace to something observable in the repository. Look for:

| Look at | It tells you |
|---|---|
| `package.json` scripts, `Makefile`, CI workflow | the exact acceptance command, verbatim — never a description of it |
| Generated files, vendored trees, lockfiles, migrations | scopes a writer must not touch freely, and who regenerates them |
| Repository shape: services, packages, infra directories | whether work is normally one scope or several, which sets topology |
| Existing `AGENTS.md` / `CLAUDE.md` / ADRs | conventions already stated; reference them, do not copy them |
| Recent reverts, incident notes, postmortems | the failures this project actually has, which are the anti-patterns worth naming |
| Deploys, migrations, published artifacts | irreversible actions that must escalate to Human |

Ask the user only for a decision no evidence can settle: a review policy the repository
has never exercised, or a boundary nobody has written down.

### 3. Test every candidate statement three times

Drop it unless it passes all three:

1. **Layer** — is it durable workflow for *this repository*? Authority belongs to the
   role contract; one task's details belong in the brief.
2. **Delta** — does the default already say it? If yes, cut it.
3. **Behaviour** — would an agent do something different because of this line? If the
   line disappeared and nothing changed, it was decoration.

The third test is the one that keeps the file short. Apply it literally: name the
action that changes.

### 4. Write it

Use [templates/WORKSPACE_PROTOCOL.md](templates/WORKSPACE_PROTOCOL.md) for shape, not as
a form to fill in. Write at `docs/WORKSPACE_PROTOCOL.md` unless the project already has
a canonical location. Prefer imperative statements naming the actor. Reference other
project documents by path instead of copying them; a protocol that duplicates
`AGENTS.md` will disagree with it within a month.

### 5. Verify

Run [checklists/protocol-gates.md](checklists/protocol-gates.md) before reporting done.
Check that named commands actually run and named paths actually exist — a protocol that
cites a stale gate command teaches the wrong thing with full authority.

## What goes where

| Content | Layer | Where it belongs |
|---|---|---|
| Who may accept work, who owns write scope, escalation authority | role contract | the room's clauses, not here |
| Acceptance command, review policy, topology per task class, project anti-patterns | **workspace** | **this file** |
| One task's objective, scope, exclusions, verification | task brief | Lead's dispatch, not here |
| Host paths, daemon inventory, model IDs, session state | none of the three | local setup record or live configuration |

## Failure modes specific to this artifact

- **Authority matrix in the protocol.** Almost every long protocol drifts into
  permissions tables. Those are the role contract; duplicating them creates two sources
  that disagree, and the copy has no enforcement.
- **Status board.** Current work, owners, and task state belong in the tracker. A
  protocol that lists in-flight work is stale on the day it merges.
- **Template placeholders shipped as truth.** `<owner>` left in a live file reads to an
  agent as a real instruction with a missing value.
- **Restating the default at length.** Produces a file every seat skims, which is worse
  than no file, because Lead now believes the rules were delivered.
