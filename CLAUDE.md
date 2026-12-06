# Working on this repository

This repository publishes agent skills for other people to install. Treat every change as a change to a released product.

## Layout and what ships

Every skill sits exactly one level deep: `skills/<bucket>/<skill>/`. No nested groups.

Shipped buckets (the skills in them are **promoted** and ship in the plugin):

- `engineering/`: building and steering a software product, including the three loops and audits.
- `productivity/`: non-code work such as writing, planning and communication.
- `tools/`: skills bound to one tool or platform, useful only to people who use it.

Not shipped:

- `in-progress/`: being tried out. Public, not in the plugin, not in the changelog. New skills start here.
- `deprecated/`: no longer shipped or maintained. Do not edit except to fix a link.

Pick the bucket by what the skill is for, not by which suite it belongs to. A suite of related skills lives side by side in one bucket, and the bucket README shows how they relate. A new bucket is a decision: add it to `SHIPPED_BUCKETS` or `UNSHIPPED_BUCKETS` in `scripts/check_skills.py`, give it a README, and record it in the changelog.
- `shared/`: the only place to edit files that several skills carry. Never edit the copies under a skill's `references/` or `scripts/` directly.

## Invariants (checked by `scripts/check_skills.py` in CI)

- Every skill sits at `skills/<bucket>/<skill>/` in a known bucket, and the bucket's `README.md` links it as `(./<skill>/SKILL.md)`.
- Every skill in `in-progress/` or `deprecated/` sets `metadata:` / `  internal: true` in its frontmatter, so the `npx skills` installer hides it (it scans folders and ignores `plugin.json`). No shipped skill sets it.
- Every promoted skill is listed in `.claude-plugin/plugin.json` under `skills`, and nothing else is.
- Every promoted skill is linked from `README.md`.
- Every `SKILL.md` has YAML frontmatter that parses, with `name` equal to its folder name and a non-empty `description`. Quote a value that contains `: `.
- `CHANGELOG.md` has a section for the version in `plugin.json`.

## When you change something

- Edited `shared/`: run `python3 scripts/sync_shared.py`, then commit the copies with it.
- Added, renamed, promoted or deprecated a skill: move the folder, set or remove `metadata.internal`, update `plugin.json`, `README.md` and both bucket READMEs, then run `scripts/link-skills.sh` to refresh local links.
- Before a commit: `python3 scripts/check_skills.py && python3 scripts/sync_shared.py --check && python3 -m unittest discover -s tests`.

## Releasing

Add the change under a new version heading in `CHANGELOG.md`, bump `version` in `.claude-plugin/plugin.json`, merge to `main`, and tag `vX.Y.Z`. The changelog states which bump a change needs. Before 1.0 a breaking change bumps the minor version; from 1.0 on, the major.

## Descriptions are triggers

A skill's `description` decides when an agent loads it. Two promoted skills must not claim the same request. When you widen one description, check the others for overlap.
