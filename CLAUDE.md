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

`shared/` is the only place to edit files that several skills carry. Never edit the copies under a skill's `references/` or `scripts/` directly.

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
- Changed what a shipped skill makes an agent do, promoted a skill, or ported one from elsewhere: first show that it changes the result (next section).
- Before a commit: `python3 scripts/check_skills.py && python3 scripts/sync_shared.py --check && python3 -m unittest discover -s tests`.

## Show that a change matters

A change ships only if it makes an agent do better than it already does without it. Reading the text cannot tell: of five proposals that looked useful on review, A/B runs found four that did not change the result.

1. **Write the case first.** Add it to the skill's `evals/evals.json` (create the file if there is none): a prompt and the assertions a good reply meets. The prompt shows the situation and never names the flaw; a prompt that hints at the answer lets every version pass. When the change could make an agent act where it should not, add a second case in which the new rule must stay silent.
2. **Make two copies** of the skill folder outside the repository, without `evals/`, so no agent can read the assertions: the skill as on `main` and the skill as changed. For a new or ported skill, the "before" side is no skill at all. A change made of parts that could each matter alone gets one copy per part, so the grade can tell which part did it.
3. **Try the "before" side once** on each case. If it already meets every assertion, the case cannot show a change: make the situation harder or pick another before the counted runs start. From then on the case and its assertions stay as written.
4. **Run subagents** on the same prompt against each copy, on a small and a large model (Haiku and Opus), at least twice each. Tell each to read the skill's `SKILL.md` and follow it, to read nothing but its skill copy and its own working directory, and to load no installed skill: the skills of this repository are installed on this machine, so they show in every subagent's skill list. Never say what is being compared. A skill that acts on code gets a small repository per run, graded afterwards by checks the agent never saw.
5. **Check each run's transcript before grading** (in Claude Code, `~/.claude/projects/<workspace>/<session>/subagents/`), not its own account. It opened its copy's `SKILL.md` and every file the change touched: a change in a reference counts only in runs that opened that reference. It opened no other copy or installed version of the skill, no `evals/` and no other run's files. A run that fails this is run again, not graded.
6. **Grade blind.** Put the replies under neutral labels in shuffled order, grade every one against the assertions, then match them to their sides. Ship the parts that changed which assertions pass and drop the rest. Record in the commit message what the runs showed, with how many runs were redone after step 5, and keep the case in `evals/evals.json` as a regression check.

Fixes to links, typos and wording that keep the meaning need no runs.

## Releasing

Add the change under a new version heading in `CHANGELOG.md`, bump `version` in `.claude-plugin/plugin.json`, merge to `main`, and tag `vX.Y.Z`. The changelog states which bump a change needs. Before 1.0 a breaking change bumps the minor version; from 1.0 on, the major.

## Descriptions are triggers

A skill's `description` decides when an agent loads it. Two promoted skills must not claim the same request. When you widen one description, check the others for overlap.
