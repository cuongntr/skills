---
type: invariants
status: draft
owner: <owner>
summary: The rules that must hold at all times, each with the check that enforces it.
---

# Invariants

A rule belongs here when breaking it corrupts data, loses work, opens a security hole
or breaks a promise to a user. Each row names its enforcing check. `not enforced yet`
is an open risk: close it with a test, an architecture check or a lint.

| ID | Rule | Enforced by |
|---|---|---|
| INV-001 | … | `<path to test or check>` \| not enforced yet |
