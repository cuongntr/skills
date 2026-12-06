# Working on this repository

This repository publishes agent skills for other people to install. Treat every change as a change to a released product.

## Layout and what ships

- `skills/<group>/<skill>/`: a promoted skill. It ships in the plugin.
- `skills/in-progress/<skill>/`: being tried out. Not shipped, not in the changelog.
- `skills/deprecated/...`: no longer shipped or maintained. Do not edit except to fix a link.
- `shared/`: the only place to edit files that several skills carry. Never edit the copies under a skill's `references/` or `scripts/` directly.

## Invariants (checked by `scripts/check_skills.py` in CI)

- Every promoted skill is listed in `.claude-plugin/plugin.json` under `skills`, and nothing else is.
- Every promoted skill is linked from `README.md`.
- Every `SKILL.md` has YAML frontmatter that parses, with `name` equal to its folder name and a non-empty `description`. Quote a value that contains `: `.
- `CHANGELOG.md` has a section for the version in `plugin.json`.

## When you change something

- Edited `shared/`: run `python3 scripts/sync_shared.py`, then commit the copies with it.
- Added, renamed, promoted or deprecated a skill: move the folder, update `plugin.json`, `README.md` and the bucket README, then run `scripts/link-skills.sh` to refresh local links.
- Before a commit: `python3 scripts/check_skills.py && python3 scripts/sync_shared.py --check && python3 -m unittest discover -s tests`.

## Releasing

Add the change under a new version heading in `CHANGELOG.md`, bump `version` in `.claude-plugin/plugin.json`, merge to `main`, and tag `vX.Y.Z`. Use a major bump for anything that breaks a project already using the skills, above all a change to identifiers, statuses or document paths in `shared/conventions.md`. The changelog states the rule.

## Descriptions are triggers

A skill's `description` decides when an agent loads it. Two promoted skills must not claim the same request. When you widen one description, check the others for overlap.
