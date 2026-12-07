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
npx skills add cuongntr/skills -g -s shaping-work        # or name the skills
npx skills update -g          # later, to pick up changes
```

Pick one route per agent: installing both gives you every skill twice. See [CHANGELOG.md](CHANGELOG.md) for what changed between versions, and which changes break a project already using the skills.

## Skills

Skills are grouped into buckets under `skills/`. Each bucket has a README listing its skills.

### Engineering

In [`skills/engineering/`](skills/engineering/README.md).

**The three loops**: one system at three time scales. Harness-neutral, model-neutral and tracker-neutral (Beads, Jira, Plane, another tracker, or a markdown file: see `shared/trackers.md`). In a new repository, start with `product-stewardship`.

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

Do not install the Beads suite alongside the three loops: they use different identifiers, statuses and document layouts. To move a project over, remove the old skills (`npx skills remove -g feature-workflow reviewing-plan converting-plan-to-beads polishing-beads implementing-beads`, or delete their folders), install the plugin, and keep the project's existing identifiers by declaring them in `.docs-conventions.json` (see `shared/conventions.md`).

## Repository layout

```text
skills/
  engineering/      product-stewardship, shaping-work, delivering-work,
                    architecture-premise-audit                              shipped
  productivity/     (empty)                                                 shipped
  tools/            authoring-workspace-protocol                            shipped
  in-progress/      skills being tried out                                  not shipped
  deprecated/       the Beads suite                                         not shipped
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

## Notes: picking UI/UX skills from elsewhere

This repository has no UI skills. These are the ones I use from other authors, as of December 2026. Install counts and descriptions change fast, so re-check a skill before relying on this list.

**Pick one skill per job.** Two skills whose descriptions both claim "review my UI" make the agent pick at random.

| Job | Skill | Notes |
| --- | --- | --- |
| Visual direction for a new page | `frontend-design` (anthropics/skills) | Short. Lists the tells of a generated page and makes the agent plan, critique, then build. |
| Design, UX critique, polish of an existing UI | [Impeccable](https://github.com/pbakaus/impeccable) | 24 commands (`critique`, `audit`, `polish`, `harden`, `adapt`…), a 62-rule slop detector. Writes `PRODUCT.md`/`DESIGN.md`, adds a hook and downloads a binary on first run. Covers `frontend-design`'s job too: use one or the other. |
| Pre-ship review checklist | `web-design-guidelines` (vercel-labs/agent-skills) | About 100 rules: accessibility, focus, forms, i18n, hydration, dark mode. Bundled, no network. Findings as `file:line`. |
| React / Next.js performance | `react-best-practices` (vercel-labs/agent-skills) | Only in React projects. |
| Check in a real browser | `webapp-testing` (anthropics/skills) | Playwright: screenshots, console, behaviour. |
| Accessibility compliance | [a11y-audit](https://github.com/snapsynapse/skill-a11y-audit) | axe-core with baselines and WCAG 2.2 / EN 301 549 mapping. Heavy; only when an audit is required. |
| Layout shift, mobile web | `fix-layout-shift`, `mobile-native` ([emilkowalski/skills](https://github.com/emilkowalski/skills)) | The rest of that set is mostly animation for React + Motion + Base UI. `fix-layout-shift`'s `compare` step needs a system `ffmpeg`. |

Two working setups:

- **Lean:** `frontend-design` + `web-design-guidelines` + `webapp-testing` (+ `react-best-practices`).
- **Full:** Impeccable + `web-design-guidelines` + `webapp-testing`, without `frontend-design`.

Skipped: `ui-ux-pro-max` (a Python search over CSV data plus logo, banner and slide skills; its description claims every UI request), Taste skill (marketing sites only; installs a Stop hook), and most generic "WCAG audit" skills (they restate what the model already knows).

**Global or per project.** Every global skill's description loads into every session, backend work included, so keep global only what is light, stack-neutral and narrowly triggered (`frontend-design`, `webapp-testing`, `web-design-guidelines`). Install the rest in the project (drop `-g`, commit `.claude/skills/`): anything stack-specific, anything that writes files into the project, adds hooks or needs Playwright or Puppeteer. Never install the same skill both ways.

```bash
cd my-frontend-app
npx skills add vercel-labs/agent-skills -s web-design-guidelines -s react-best-practices
npx impeccable install        # per project; then /impeccable init
```

**Before installing a third-party skill**, read its `SKILL.md` and scripts. Look for hooks in the frontmatter, binaries or network calls, calls to outside AI APIs, files written into the project root, and a description that claims every UI request. Prefer skills that carry what the model lacks (exact values, checklists, tooling) over ones that restate basics.

## License

[MIT](LICENSE)
