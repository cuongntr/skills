# Deprecated

Skills that are no longer shipped or maintained. They are kept for reference and for projects that still run on them. They are not in the plugin and `scripts/link-skills.sh` does not link them.

- **beads-workflow/**: `feature-workflow`, `reviewing-plan`, `converting-plan-to-beads`, `polishing-beads`, `implementing-beads`. Replaced by the three loops (`skills/three-loops/`), which treat Beads as one tracker among several. Do not install both: they use different identifiers, statuses and document layouts. A project moving over keeps its identifiers by declaring them in `.docs-conventions.json` (see `shared/conventions.md`).
