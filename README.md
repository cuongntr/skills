# Agent Skills

Skills for AI coding agents that build a product over a long time: keep the product's direction and living docs true, shape requests into work that is ready to build, and deliver each piece with evidence. Harness-neutral, model-neutral and tracker-neutral.

## Install

**Claude Code** (updates itself):

```bash
claude plugin marketplace add cuongntr/skills
claude plugin install cuongntr-skills@cuongntr
```

On Claude Code 2.1.275 or later, in a session: `/plugin install cuongntr-skills --marketplace cuongntr/skills`.

**Codex, Cursor, OpenCode and other agents**, with the [`skills`](https://github.com/vercel-labs/skills) CLI (editable copies, updated by hand):

```bash
npx skills add cuongntr/skills/skills/engineering -g    # one bucket
npx skills add cuongntr/skills -g -s product-stewardship -s shaping-work -s delivering-work   # or name the skills
npx skills update -g          # later, to pick up changes
```

Pick one route per agent: installing both gives you every skill twice. See [CHANGELOG.md](CHANGELOG.md) for what changed between versions, and which changes break a project already using the skills.

## Skills

Skills are grouped into buckets under `skills/`. Each bucket has a README listing its skills.

### Engineering

In [`skills/engineering/`](skills/engineering/README.md).

**The three loops**: one system at three time scales. Harness-neutral, model-neutral and tracker-neutral (Beads, Jira, Plane, another tracker, or a markdown file: see `shared/trackers.md`). Install the three together: each hands work to the others by name. In a new repository, or one you take over, start with `product-stewardship`.

| Skill | Loop | Purpose |
| --- | --- | --- |
| [`product-stewardship`](skills/engineering/product-stewardship/) | product (weeks) | Keep the living layer true and small: product PRD, glossary, architecture, invariants, decisions, roadmap, `AGENTS.md`. Direction reviews. |
| [`shaping-work`](skills/engineering/shaping-work/) | feature (days) | Route a request by risk, write only the documents that risk calls for, get them independently reviewed, publish work items. |
| [`delivering-work`](skills/engineering/delivering-work/) | task (hours) | Take one work item from ready to done with evidence, verify in proportion to risk, close the feature back into the living docs. |

```text
product-stewardship ── living docs ──▶ shaping-work ── work items ──▶ delivering-work
        ▲                                                                   │
        └──────────────── fold the finished feature back ──────────────────┘
```

**Audits**

| Skill | Purpose |
| --- | --- |
| [`architecture-premise-audit`](skills/engineering/architecture-premise-audit/) | Test whether a project is built around the right system archetype. |

### Tools

In [`skills/tools/`](skills/tools/README.md). Each is useful only if you use that tool.

| Skill | Purpose |
| --- | --- |
| [`authoring-workspace-protocol`](skills/tools/authoring-workspace-protocol/) | Create concise repository-specific workspace protocol overrides for paseo-room. |

### Productivity

In [`skills/productivity/`](skills/productivity/README.md). Empty for now.

### Not shipped

- [`skills/in-progress/`](skills/in-progress/README.md): skills being tried out. Public, but not in the plugin.
- [`skills/deprecated/`](skills/deprecated/README.md): the Beads suite (`feature-workflow`, `reviewing-plan`, `converting-plan-to-beads`, `polishing-beads`, `implementing-beads`), replaced by the three loops.

Do not install the Beads suite alongside the three loops: they use different identifiers, statuses and document layouts. To move a project over, remove the old skills (`npx skills remove -g feature-workflow reviewing-plan converting-plan-to-beads polishing-beads implementing-beads`, or delete their folders), install the plugin, and let `product-stewardship` take the repository over: the project keeps the identifiers it already has (its `references/adopting.md`).

### UI skills from other authors

This repository has no UI skills. [`docs/ui-skills.md`](docs/ui-skills.md) notes which ones from other authors to use for which job.

## Repository layout

```text
skills/
  engineering/      product-stewardship, shaping-work, delivering-work,
                    architecture-premise-audit                              shipped
  productivity/     (empty)                                                 shipped
  tools/            authoring-workspace-protocol                            shipped
  in-progress/      skills being tried out                                  not shipped
  deprecated/       the Beads suite                                         not shipped
docs/               notes that belong to no skill
shared/             sources copied into the three-loops skills
scripts/            sync_shared.py, check_skills.py, link-skills.sh
tests/              tests for the shared scripts and the repository checks
.claude-plugin/     plugin and marketplace manifests
```

Each skill is self-contained in its own directory, with `SKILL.md` as the entry point and optional templates, references, scripts and evals alongside it.

## Working on the skills

Rules for changing this repository are in [CLAUDE.md](CLAUDE.md). In short:

```bash
scripts/link-skills.sh                    # symlink this checkout's skills into ~/.claude/skills and ~/.agents/skills
python3 scripts/sync_shared.py            # after editing shared/: copy into the skills
python3 scripts/check_skills.py           # manifest, README, frontmatter and changelog agree
python3 scripts/sync_shared.py --check    # nothing drifted
python3 -m unittest discover -s tests
```

CI runs the last three on every pull request.

## License

[MIT](LICENSE)
