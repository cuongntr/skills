# Agent Skills

A focused collection of reusable skills for AI coding agents, covering product direction, feature shaping, delivery, and architecture review.

## Layout

```text
skills/
  three-loops/      product-stewardship, shaping-work, delivering-work
  beads-workflow/   feature-workflow, reviewing-plan, converting-plan-to-beads, polishing-beads, implementing-beads
  audits/           architecture-premise-audit
  paseo-room/       authoring-workspace-protocol
shared/             sources copied into the three-loops skills
scripts/  tests/    the sync script and the tests for the shared scripts
```

## Suite 2: three loops

In `skills/three-loops/`.

For new projects. Harness-neutral, model-neutral and tracker-neutral: the same three skills work with beads, Jira, Plane, another tracker, or a markdown file.

| Skill | Loop | Purpose |
| --- | --- | --- |
| [`product-stewardship`](skills/three-loops/product-stewardship/) | product (weeks) | Keep the living layer true and small: product PRD, glossary, architecture, invariants, decisions, roadmap, `AGENTS.md`. Direction reviews. |
| [`shaping-work`](skills/three-loops/shaping-work/) | feature (days) | Route a request by risk, write only the documents that risk calls for, get them independently reviewed, publish work items. |
| [`delivering-work`](skills/three-loops/delivering-work/) | task (hours) | Take one work item from ready to done with evidence, verify in proportion to risk, close the feature back into the living docs. |

```text
product-stewardship ── living docs ──▶ shaping-work ── work items ──▶ delivering-work
        ▲                                                                   │
        └──────────────── fold the finished feature back ──────────────────┘
```

Shared between them, edited only under [`shared/`](shared/) and copied into each skill by `scripts/sync_shared.py`:

| File | What it is |
| --- | --- |
| `conventions.md` | One home per kind of fact, the document layout, frontmatter, the three statuses, the identifier registry, the work-package format. |
| `trackers.md` | What a tracker must do, and the mapping for a markdown file, beads, Jira and Plane. |
| `scripts/docs_lint.py` | Checks a repository against the conventions. Standard library only. |
| `scripts/work_items.py` | Validates a plan's work packages, exports them as work items, computes what is ready, and tracks status in `work-items.md` for a project with no tracker. |

After editing anything under `shared/`:

```bash
python3 scripts/sync_shared.py            # copy into the skills
python3 scripts/sync_shared.py --check    # verify nothing drifted
python3 -m unittest discover -s tests     # tests for the shared scripts
```

## Suite 1: feature workflow with Beads

In `skills/beads-workflow/`. The original suite, kept unchanged for repositories that already run on it.

| Skill | Purpose |
| --- | --- |
| [`feature-workflow`](skills/beads-workflow/feature-workflow/) | Guide a feature from intake through design, planning, implementation, and closure. |
| [`reviewing-plan`](skills/beads-workflow/reviewing-plan/) | Improve execution plans before task decomposition. |
| [`converting-plan-to-beads`](skills/beads-workflow/converting-plan-to-beads/) | Convert reviewed plans into dependency-aware Beads task graphs. |
| [`polishing-beads`](skills/beads-workflow/polishing-beads/) | Audit and improve Beads for implementation readiness. |
| [`implementing-beads`](skills/beads-workflow/implementing-beads/) | Select, implement, verify, and close actionable Beads. |

```text
feature-workflow
  → reviewing-plan
  → converting-plan-to-beads
  → polishing-beads
  → implementing-beads
```

Do not install both suites into the same project's workflow: they use different identifiers, statuses and document layouts. A repository moving from suite 1 keeps its existing identifiers by declaring them in `.docs-conventions.json` (see `shared/conventions.md`).

## Other skills

| Skill | Purpose |
| --- | --- |
| [`architecture-premise-audit`](skills/audits/architecture-premise-audit/) | Test whether a project is built around the right system archetype. |
| [`authoring-workspace-protocol`](skills/paseo-room/authoring-workspace-protocol/) | Create concise repository-specific workspace protocol overrides. Specific to paseo-room. |

Each skill is self-contained in its own directory, with `SKILL.md` as the entry point and optional templates, references, checklists, or evaluations alongside it.

## Installation

With the [`skills`](https://github.com/vercel-labs/skills) CLI, which copies each skill to `~/.agents/skills/` and links it into the agents you select. Install one group, or name the skills:

```bash
npx skills add cuongntr/agent-skills/skills/three-loops -g
npx skills add cuongntr/agent-skills -g -s architecture-premise-audit
npx skills update -g          # later, to pick up changes
```

The CLI records each skill's folder at install time. If a skill was installed before the folders were grouped under `skills/`, remove it and add it again once; otherwise `update` reports nothing new for it.

Or by hand: clone the repository, then copy or symlink the skills you need into your agent's skills directory.

```bash
git clone git@github.com:cuongntr/agent-skills.git
for s in product-stewardship shaping-work delivering-work; do
  ln -s "$PWD/agent-skills/skills/three-loops/$s" ~/.agents/skills/$s
done
```

Paths and discovery conventions may vary by agent runtime.
