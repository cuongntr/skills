# Deprecated

Skills that are no longer shipped or maintained. They are kept for reference and for projects that still run on them. They are not in the plugin, `scripts/link-skills.sh` does not link them, and each sets `metadata.internal: true` so the `npx skills` installer hides them.

## The Beads suite

Replaced by the three loops in [`engineering/`](../engineering/README.md), which treat Beads as one tracker among several. Do not install both: they use different identifiers, statuses and document layouts. A project moving over keeps its identifiers by declaring them in `.docs-conventions.json` (see `shared/conventions.md`); `product-stewardship` takes it over (its `references/adopting.md`).

- **[feature-workflow](./feature-workflow/SKILL.md)**: Guide a feature from intake through design, planning, implementation and closure. Replaced by `shaping-work` and `delivering-work`.
- **[reviewing-plan](./reviewing-plan/SKILL.md)**: Improve execution plans before task decomposition. Replaced by the independent review in `shaping-work`.
- **[converting-plan-to-beads](./converting-plan-to-beads/SKILL.md)**: Convert reviewed plans into dependency-aware Beads task graphs. Replaced by work-item publishing in `shaping-work`.
- **[polishing-beads](./polishing-beads/SKILL.md)**: Audit and improve Beads for implementation readiness. Replaced by `shaping-work`.
- **[implementing-beads](./implementing-beads/SKILL.md)**: Select, implement, verify and close actionable Beads. Replaced by `delivering-work`.
