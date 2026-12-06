# Changelog

Versions follow [semver](https://semver.org/). For these skills, a **major** bump is any change that breaks a project already using them: a renamed identifier, status or document path in `conventions.md`, or a removed skill. A **minor** bump adds a skill or a behaviour. A **patch** fixes wording or a bug without changing what a project has to look like.

The version lives in `.claude-plugin/plugin.json`. Each release is a git tag `vX.Y.Z` on `main`.

## 0.1.0 - 2026-12-06

First versioned release.

- Ship as a Claude Code plugin (`cuongntr-skills`), listing exactly the promoted skills.
- Promoted: `product-stewardship`, `shaping-work`, `delivering-work`, `architecture-premise-audit`, `authoring-workspace-protocol`.
- Deprecated: the Beads suite (`feature-workflow`, `reviewing-plan`, `converting-plan-to-beads`, `polishing-beads`, `implementing-beads`) moved to `skills/deprecated/beads-workflow/`. It is no longer shipped; the three loops replace it and already work with Beads as a tracker.
