# Changelog

Versions follow [semver](https://semver.org/). For these skills, a **major** bump is any change that breaks a project already using them: a renamed identifier, status or document path in `conventions.md`, or a removed skill. A **minor** bump adds a skill or a behaviour. A **patch** fixes wording or a bug without changing what a project has to look like.

The version lives in `.claude-plugin/plugin.json`. Each release is a git tag `vX.Y.Z` on `main`.

## 0.2.0 - 2026-12-06

Skills are grouped into domain and lifecycle buckets, one level deep: `skills/<bucket>/<skill>/`.

- Shipped buckets: `engineering/` (`product-stewardship`, `shaping-work`, `delivering-work`, `architecture-premise-audit`), `tools/` (`authoring-workspace-protocol`), `productivity/` (empty).
- Not shipped: `in-progress/`, `deprecated/` (the Beads suite, now flat in the bucket).
- Each bucket has a README listing its skills; `scripts/check_skills.py` enforces the layout and the bucket READMEs.

Skill names are unchanged, so plugin users need do nothing. If you installed with `npx skills add` by folder path (`skills/three-loops`, `skills/audits`, `skills/paseo-room`), `npx skills update` no longer finds those folders: remove the skills and add them again from the new paths.

## 0.1.0 - 2026-12-06

First versioned release.

- Ship as a Claude Code plugin (`cuongntr-skills`), listing exactly the promoted skills.
- Promoted: `product-stewardship`, `shaping-work`, `delivering-work`, `architecture-premise-audit`, `authoring-workspace-protocol`.
- Deprecated: the Beads suite (`feature-workflow`, `reviewing-plan`, `converting-plan-to-beads`, `polishing-beads`, `implementing-beads`) moved to `skills/deprecated/beads-workflow/` (flattened into `skills/deprecated/` in 0.2.0). It is no longer shipped; the three loops replace it and already work with Beads as a tracker.
