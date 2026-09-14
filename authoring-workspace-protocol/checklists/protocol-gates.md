# Protocol gates

Run before reporting a protocol done. These are review conditions, not checkboxes to
tick from the draft alone — check each against the repository.

## Layer

- [ ] No statement assigns authority, acceptance rights, or write ownership. Those are
      the role contract's, and a copy here has no enforcement.
- [ ] No statement describes one current task, ticket, or in-flight change.
- [ ] No host paths, model IDs, daemon inventory, or session state.

## Delta

- [ ] Every statement either differs from the default or has no default to differ from.
- [ ] A default rule this repository does not want is **removed in writing**, not by
      omission.
- [ ] Nothing is copied from `AGENTS.md` or another project document; they are
      referenced by path.

## Behaviour

- [ ] For each statement, the reviewer can name the action that changes because of it.
- [ ] Commands are exact and copied from where they are defined.
- [ ] Cited commands run and cited paths exist, checked now, not assumed.

## Limits

- [ ] Peer gains no orchestration; Supervisor and Peer gain no technical acceptance.
- [ ] No more than one writable implementer at a time.
- [ ] No Human-owned decision — product goals, priority, material cost, external
      effects, irreversible risk — is moved to an agent.

## Hygiene

- [ ] No unresolved `<placeholder>` remains.
- [ ] The file is at the canonical path; any legacy `WORKSPACE_PROTOCAL.md` was handled
      deliberately and there is exactly one protocol.
- [ ] The file is short enough that quoting one rule into a brief is easier than
      sending the file.
