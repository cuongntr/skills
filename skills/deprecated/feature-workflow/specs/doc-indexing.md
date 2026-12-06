---
type: spec
feature: doc-indexing
status: Draft
summary: Add machine-readable frontmatter to every artifact and maintain a Tier-1 index so the skill can answer position/dedup queries without loading whole docs/ trees into context.
updated: 2026-05-30
---

# Spec — Doc Indexing for `feature-workflow`

> **Status: Draft.** First pass; intentionally incomplete in places marked *Open*. Iterate before implementing.
>
> **Workflow compatibility note:** this draft predates risk-based progressive disclosure. It is not workflow authority and must not be implemented as written: gates are conditional by artifact/path, plan lifecycle is `Draft → Active → Archived`, and a manually mirrored index must not become an additional gate. Rebase the proposal on the current `SKILL.md` and `references/decision-gates.md` before approval.

## 1. Background

The `feature-workflow` skill reads `docs/` in three places:

- **Step 0** — project context (templates, ADRs, conventions).
- **Resume** — "where am I?" — reconstruct current step from on-disk state.
- **Scan-for-reuse** — before creating any artifact, check if a PRD/design/plan/ADR already covers it.

On a small project this works. On a large project (≥50 docs across `docs/product/`, `docs/design/`, `docs/plans/`, `docs/adr/`), the cost of loading even titles + Status fields grows linearly and starts to dominate the agent's context window. Worse, the agent re-pays this cost on every session because nothing is cached.

The information actually needed for *most* queries is metadata — type, feature it belongs to, status, a one-line summary — not full content. Full content is only needed once a small candidate set has been identified.

This is the same shape as the bead problem (`bv --robot-triage` returns a distilled view instead of the whole graph). The solution shape should be the same: a **thin query/metadata layer** that lives outside the context window for I/O and returns a compact, structured result.

## 2. Goals

1. **Cut context cost** for position and dedup queries by ~10–100× on medium-to-large projects, by reading metadata-only first and full files only on demand.
2. **Preserve zero-install** — the default path must work in any harness, with no external CLI, no DB, no embedding model.
3. **Preserve "derive from disk"** — no source-of-truth lives only in a cache or DB. Whatever is added must be reproducible from files in git.
4. **Graceful degradation** — if a search/index tool happens to be installed (e.g. `qmd`, `rg`), the skill may use it as an accelerator; if not, it falls back to the zero-install path with no loss of correctness.
5. **Same conditional gate model** — adding the index does not weaken an applicable gate (prd-ready / design-ready / plan-ready-for-beads / feature-done), does not make an omitted artifact mandatory, and does not add an index gate.

## 3. Non-goals

- **No vector search, no embeddings, no rerank model** in the default path. The analysis in the design conversation concluded these solve only ~1/3 of queries (semantic dedup) and break zero-install / reintroduce stale-cache bugs. They may appear later as an optional accelerator behind a capability check, but the spec does not commit to them.
- **No bead-state mirroring in the index.** Bead state stays in beads (`br`/`bv`/`bd`). Mixing them would duplicate state and invite drift.
- **No automatic file mutation by tooling.** The agent updates the index as a step in each gate, the same way it updates revision history today. A CLI to regenerate the index from frontmatter is optional and listed under future work.
- **No multi-repo aggregation.** The index covers `docs/` of one repo. This matches the existing "Scope boundary" note in `SKILL.md`.

## 4. Design

### 4.1 Two layers, with one source of truth

```
artifact files (frontmatter)   ← source of truth (machine-readable + human-readable)
        │
        ▼ (derived, regenerable, committed for diff-ability)
docs/feature-index.md          ← Tier-1 index, one row per artifact
```

The frontmatter is authoritative. The index is a flattened, regenerable view. If the two disagree, **frontmatter wins** and the index is corrected (this is enforced by a drift check during Resume — see §4.4).

### 4.2 Frontmatter schema (per artifact)

Added to every PRD, Technical Design, Implementation Plan, ADR, Delta-Change, Post-mortem:

```yaml
---
type: prd | design | plan | adr | change | post-mortem
feature: <slug>              # required. The key that ties artifacts of one feature together.
status: <per-type enum>      # required. Reuses the existing per-type lifecycle from artifact-map.md.
summary: <one-line what+why> # required. Optimized for LLM dedup scanning.
updated: YYYY-MM-DD          # required. Bumped whenever Status changes or content changes materially.
owner: <name | team>         # optional.
supersedes: <path>           # optional. For replacements.
related: [<path>, ...]       # optional. Cross-links to other artifacts.
---
```

**Per-type `status` enums** (must match `references/artifact-map.md` exactly — single source of truth for lifecycles):

- `prd` → `Draft | Review | Accepted`
- `design` → `Draft | Active | Superseded | Archived`
- `adr` → `Draft | Accepted | Superseded`
- `plan` → `Draft | Active | Archived | Superseded`
- `change` → `Draft | Accepted | Applied`
- `post-mortem` → `Active`

If `artifact-map.md` ever changes a lifecycle, the schema follows. There is no second copy here.

### 4.3 Tier-1 index format

`docs/feature-index.md` — committed, human-reviewable, one row per artifact:

```markdown
# Feature Index

<!-- Tier-1 index. Derived from each artifact's YAML frontmatter (frontmatter is the source of truth).
     Maintained as the final step of every gate (see checklists/*.md).
     To rebuild from scratch: glob docs/**/*.md, parse frontmatter, regenerate this table. -->

| Feature | Type | Path | Status | Summary | Updated |
|---|---|---|---|---|---|
| user-avatar-upload | prd    | docs/product/user-avatar-upload.md          | Accepted | Let users upload a profile picture | 2026-05-20 |
| user-avatar-upload | design | docs/design/platform/user-avatar-upload.md  | Active   | REST upload + S3 storage + thumb job | 2026-05-22 |
| user-avatar-upload | plan   | docs/plans/user-avatar-upload-implementation-plan.md | Active | 8 leaves, FE+BE, 3 phases | 2026-05-25 |
```

**Why a Markdown table, not YAML / JSONL / SQLite:**
- LLMs parse it natively; no extra tooling needed in the read path.
- `git diff` shows row-level changes clearly; reviewable in PRs.
- Survives merges better than YAML lists or binary stores.
- Zero install for both producers and consumers.

**Sort order**: by `Feature` then `Type` (PRD → Design → ADR → Plan → Change → Post-mortem) for stable diffs.

### 4.4 Maintenance protocol

The index is maintained by the agent as part of existing gates. No background tooling required.

- **prd-ready gate, when a PRD exists** → add/update the PRD row.
- **design-ready gate, when a design exists** → add/update the design row.
- **plan-ready-for-beads gate, when conversion is used** → add/update the plan row.
- **feature-done gate** → flip statuses to terminal (`Archived` for plans, etc.) and update `Updated` dates.
- **Delta-change accepted** → add the `change` row.

A new bullet is added to each gate checklist: *"Frontmatter in this artifact matches the row in `docs/feature-index.md`; if not, update the index row before passing the gate."*

**Drift check during Resume** (cheap, automatic): the Resume procedure globs `docs/**/*.md` and compares paths to index rows. If either side has rows the other lacks, it surfaces the diff to the user before reporting current step. This is the safety net that lets us avoid a CLI in the default path.

### 4.5 Read protocol — when to use which layer

| Query | Reads |
|---|---|
| "Where am I?" / Resume | Index only + bead state. Never opens artifact files unless drift detected. |
| Step 0 — project context | Index for "what artifacts exist"; full files only for ADRs and conventions docs. |
| Scan-for-reuse before creating an artifact | Index + LLM does semantic match on `Summary` column. Open full file only for 1–2 plausible candidates. |
| Filling a gate checklist | Open the specific artifact in scope. Index not used. |
| Closing a feature | Index for the bulk status flips; artifact files for revision history. |

### 4.6 Optional accelerator (capability check, not a dependency)

If `which qmd` (or another configured search CLI) succeeds, the skill **may** use it for §4.5 row 3 (scan-for-reuse) on large corpora. Otherwise fall back to the index + LLM path. The skill must never **require** an external tool.

Trigger heuristic for using the accelerator: the index itself exceeds ~10k tokens (i.e. hundreds of artifacts). Below that, the index-in-context path is strictly cheaper and simpler.

The accelerator is a *query helper*, not a source of truth. Its cache file is gitignored.

## 5. Integration points (files to change)

Listed for review; not implemented yet.

**New file**
- `feature-workflow/references/doc-index.md` — the canonical spec of the frontmatter schema, index format, maintenance protocol, and accelerator capability check. This is what `SKILL.md` and checklists link to.

**Modified — templates** (add frontmatter block at top; drop fields the frontmatter now owns to avoid duplication — see §7 Open Decision A)
- `templates/prd-minimal.md`
- `templates/technical-design-minimal.md`
- `templates/plan-minimal.md`
- `templates/change.md`

**Modified — read paths**
- `SKILL.md` Step 0 → "read `docs/feature-index.md` first; open full files on demand."
- `SKILL.md` Resume → derive position from index + bead state; run drift check.
- `SKILL.md` Scan-for-reuse step → consult index first; optionally use accelerator.
- `references/artifact-map.md` → add `docs/feature-index.md` as an artifact; note each tier carries frontmatter.
- `references/project-context.md` → "if no index yet, build one by globbing frontmatter" fallback row.

**Modified — maintenance**
- `checklists/prd-ready.md`, `design-ready.md`, `plan-ready-for-beads.md`, `feature-done.md` → add the "index row matches frontmatter" item.
- `PROCESS.md` → one-line mention in lifecycle; add `references/doc-index.md` to further-reading.

**Future / optional**
- `evals/evals.json` → add cases: "resume via index", "scan-for-reuse on a corpus with 50+ docs", "drift between frontmatter and index".
- A small Node/Bun script `bin/regen-index.mjs` that globs frontmatter and rewrites the table. Optional. Stateless, no DB.

## 6. Rollout plan

**Phase 1 — Foundation, no behavior change** (low risk, self-contained)
1. Create `references/doc-index.md` (schema + format + protocol).
2. Add frontmatter block to the 4 templates.
3. Bootstrap `docs/feature-index.md` with a single example row (or leave empty with the header comment).

→ *Pause for review.*

**Phase 2 — Wire reads**
4. Edit `SKILL.md` Step 0, Resume, Scan-for-reuse to consult the index.
5. Edit `artifact-map.md` and `project-context.md` for the index file + fallback.

→ *Pause for review.*

**Phase 3 — Wire maintenance** (closes the loop, makes the index stay correct)
6. Add the index-update item to the 4 gate checklists.
7. Add the drift-check step to Resume (already wired in Phase 2 read path; this just formalizes how it's reported).

→ *Pause for review.*

**Phase 4 — Optional / future**
8. Capability-check branch for `qmd`/search CLI in Scan-for-reuse.
9. `bin/regen-index.mjs` helper.
10. Evals.

Each phase is independently committable and revertable. Phase 1 alone is harmless even if Phase 2 is never done (it just adds metadata).

## 7. Open decisions (need user input before implementing)

**A. Templates already have a metadata table with `Status` / `Owner`. Frontmatter would duplicate.**
- A1: Drop those fields from the visible table; frontmatter becomes the only carrier. *Reduces drift risk. Less human-skim-friendly.* ← author leans here
- A2: Keep both. *Easier to read at a glance. Risk: drift between table and frontmatter.*

**B. Where does `docs/feature-index.md` live for projects that put docs elsewhere?**
- B1: Always at `docs/feature-index.md`. Simple, predictable.
- B2: Path comes from `AGENTS.md` / project context, defaults to `docs/feature-index.md`. More flexible, but more decisions per project.

**C. Should the index include closed/archived artifacts indefinitely, or be pruned?**
- C1: Keep everything; status column is enough to filter. *Full history.*
- C2: Move archived rows to `docs/feature-index-archive.md`. *Keeps active index small.*

**D. Index entry for the bead set itself (one row per feature pointing at `.beads/`)?**
- D1: Yes — gives a unified per-feature view.
- D2: No — bead state is the bead skill's concern; mirroring it here is the duplication this spec explicitly avoids. ← author leans here

**E. What does the agent do when it finds frontmatter in a file but no index row (or vice versa)?**
- E1: Report and stop, ask the user.
- E2: Auto-correct (regenerate the row from frontmatter, or remove the orphan row), report what it did.
- E3: Report at Resume time but do not block other work. ← author leans here

## 8. Success criteria

- A medium project (≥50 artifacts) can answer "where am I?" in one index read instead of N file reads.
- Scan-for-reuse on the same project produces a candidate set without opening every PRD/design.
- After 5 sessions of normal use, the index has zero drift versus frontmatter (drift-check confirms).
- The skill still works correctly on a fresh project with no index at all (Phase 1 of a feature creates the first index entry as part of its prd-ready gate).
- No new external dependency is required for the default path; `which qmd` returning non-zero changes nothing about correctness.

## 9. Risks & mitigations

| Risk | Mitigation |
|---|---|
| Agent forgets to update the index → drift | Drift check in Resume catches it within one session of work. Index-update item in every gate checklist makes it a first-class task. |
| Frontmatter schema drift over time as new artifact types appear | Schema lives in `references/doc-index.md` (single source). New types added explicitly there. Templates reference it. |
| Two artifacts use the same `feature` slug accidentally | Drift check can flag duplicate-feature-with-different-type-overlap. Add to checklist evals. |
| Markdown table gets large enough to be unwieldy | At that scale (~100s of rows), Phase 4 accelerator (qmd / rg / FTS) becomes worthwhile. The migration path is clean because frontmatter is the source of truth. |
| Projects on Windows / non-POSIX paths | Use forward slashes in the `Path` column; treat as repo-relative POSIX paths everywhere. Document this in `doc-index.md`. |

## 10. Out of scope (for this spec)

- Cross-repo aggregation.
- Renaming the existing `Status` lifecycles in `artifact-map.md`.
- Migrating existing repos that already have non-frontmatter docs (one-time bootstrap is mentioned in Phase 1 step 3 but not specified here).
- A web/TUI viewer for the index.

## 11. Revision history

| Date | Author | Change |
|---|---|---|
| 2026-05-30 | (draft) | Initial draft for review. |
