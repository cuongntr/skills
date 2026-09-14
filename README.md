# Agent Skills

A focused collection of reusable skills for AI coding agents, covering feature delivery, execution planning, task graphs, and architecture review.

## Skills

| Skill | Purpose |
| --- | --- |
| [`feature-workflow`](feature-workflow/) | Guide a feature from intake through design, planning, implementation, and closure. |
| [`reviewing-plan`](reviewing-plan/) | Improve execution plans before task decomposition. |
| [`converting-plan-to-beads`](converting-plan-to-beads/) | Convert reviewed plans into dependency-aware Beads task graphs. |
| [`polishing-beads`](polishing-beads/) | Audit and improve Beads for implementation readiness. |
| [`implementing-beads`](implementing-beads/) | Select, implement, verify, and close actionable Beads. |
| [`architecture-premise-audit`](architecture-premise-audit/) | Test whether a project is built around the right system archetype. |
| [`authoring-workspace-protocol`](authoring-workspace-protocol/) | Create concise repository-specific workspace protocol overrides. |

## Typical flow

```text
feature-workflow
  → reviewing-plan
  → converting-plan-to-beads
  → polishing-beads
  → implementing-beads
```

Each skill is self-contained in its own directory, with `SKILL.md` as the entry point and optional templates, references, checklists, or evaluations alongside it.

## Installation

Clone the repository, then copy or symlink the skills you need into your agent's skills directory:

```bash
git clone git@github.com:cuongntr/agent-skills.git
ln -s "$PWD/agent-skills/feature-workflow" ~/.agents/skills/feature-workflow
```

Paths and discovery conventions may vary by agent runtime.
