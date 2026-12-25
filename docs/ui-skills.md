# Picking UI/UX skills from other authors

This repository has no UI skills. These are the ones I use from other authors, as of December 2026. Install counts and descriptions change fast, so re-check a skill before relying on this list.

## Pick one skill per job

Two skills whose descriptions both claim "review my UI" make the agent pick at random.

| Job | Skill | Notes |
| --- | --- | --- |
| Visual direction for a new page | `frontend-design` (anthropics/skills) | Short. Lists the tells of a generated page and makes the agent plan, critique, then build. |
| Design, UX critique, polish of an existing UI | [Impeccable](https://github.com/pbakaus/impeccable) | 24 commands (`critique`, `audit`, `polish`, `harden`, `adapt`…), a 62-rule slop detector. Writes `PRODUCT.md`/`DESIGN.md`, adds a hook and downloads a binary on first run. Covers `frontend-design`'s job too: use one or the other. |
| Pre-ship review checklist | `web-design-guidelines` (vercel-labs/agent-skills) | About 100 rules: accessibility, focus, forms, i18n, hydration, dark mode. Bundled, no network. Findings as `file:line`. |
| React / Next.js performance | `react-best-practices` (vercel-labs/agent-skills) | Only in React projects. |
| Check in a real browser | `webapp-testing` (anthropics/skills) | Playwright: screenshots, console, behaviour. |
| Accessibility compliance | [a11y-audit](https://github.com/snapsynapse/skill-a11y-audit) | axe-core with baselines and WCAG 2.2 / EN 301 549 mapping. Heavy; only when an audit is required. |
| Layout shift, mobile web | `fix-layout-shift`, `mobile-native` ([emilkowalski/skills](https://github.com/emilkowalski/skills)) | The rest of that set is mostly animation for React + Motion + Base UI. `fix-layout-shift`'s `compare` step needs a system `ffmpeg`. |

## Two working setups

- **Lean:** `frontend-design` + `web-design-guidelines` + `webapp-testing` (+ `react-best-practices`).
- **Full:** Impeccable + `web-design-guidelines` + `webapp-testing`, without `frontend-design`.

## Skipped

`ui-ux-pro-max` (a Python search over CSV data plus logo, banner and slide skills; its description claims every UI request), Taste skill (marketing sites only; installs a Stop hook), and most generic "WCAG audit" skills (they restate what the model already knows).

## Global or per project

Every global skill's description loads into every session, backend work included, so keep global only what is light, stack-neutral and narrowly triggered (`frontend-design`, `webapp-testing`, `web-design-guidelines`). Install the rest in the project (drop `-g`, commit `.claude/skills/`): anything stack-specific, anything that writes files into the project, adds hooks or needs Playwright or Puppeteer. Never install the same skill both ways.

```bash
cd my-frontend-app
npx skills add vercel-labs/agent-skills -s web-design-guidelines -s react-best-practices
npx impeccable install        # per project; then /impeccable init
```

## Before installing a third-party skill

Read its `SKILL.md` and scripts. Look for hooks in the frontmatter, binaries or network calls, calls to outside AI APIs, files written into the project root, and a description that claims every UI request. Prefer skills that carry what the model lacks (exact values, checklists, tooling) over ones that restate basics.
