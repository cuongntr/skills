# Decision Gates — How to use

Artifact-bearing and closure phases can have a **gate**. A gate is not bureaucracy; it is one question: **"Enough context to enter the selected next path?"**

There are 4 gate types. They are **not four universal passes**; each runs only when its input artifact or closure profile applies:

| Gate | Before → After | Checklist |
|---|---|---|
| `prd-ready` | PRD → next selected artifact/path | `checklists/prd-ready.md` |
| `design-ready` | Technical Design → selected delivery path | `checklists/design-ready.md` |
| `plan-ready-for-beads` | Plan → Convert to Beads | `checklists/plan-ready-for-beads.md` |
| `feature-done` | Implement done → Close + Archive | `checklists/feature-done.md` |

## How to take the user through a gate (don't read every line)

Anti-pattern: paste the entire 15-line checklist and ask the user to "confirm each item".

Right way: you (the skill) **self-evaluate** the checklist against the existing artifact. If pass → report concisely to the user. If fail → report the specific failed items and suggest fixes.

Recommended format:

```
Gate: prd-ready
✓ Personas + journeys: present
✓ REQ-NNN with AC: present (REQ-001 through REQ-005)
✗ Out of scope: section missing
✗ Phase roadmap: present but uses bare "MVP", needs to change to "Phase 1 MVP"

→ Suggestion: add the 2 items above then move to Technical Design.
```

Only ask the user when something you cannot self-evaluate (e.g. "who is the owner", "what's the phase deadline").

## Gate principles

### A gate is "good enough", not "perfect"

The PRD does not need to answer every future question — just enough to begin meaningful design. Leaving Open Questions in the artifact (with owner + status) is acceptable.

### A failed gate is not a reason to stop

Most of the time, a failed gate is **5-10 minutes of filling in 1-2 missing items** then moving on. Don't treat a gate fail as a serious red flag — that's exactly what gates are for.

### Some gate fails are real red flags

Be wary when:
- `prd-ready` fails because **affected actors are unclear** or **success evidence is absent** → scope cannot be validated. Personas/journeys are blocking only when user/operator behavior shapes the requirement.
- `design-ready` makes an architectural choice but has **no governing ADR/convention check** → may be implicitly overriding a decision. Stop and verify.
- `plan-ready-for-beads` fails because **no per-WP exit condition** or **no locked phase scope** → beads will be unready, polish will burn many passes. Investing here saves later.

### Applicability — authoritative routing and gate source

Classify every item as one of:

- **Required always for this gate** — omission fails the gate.
- **Required when applicable** — a named trigger makes it required; otherwise mark `N/A — <reason>` once, without filler sections.
- **Warning / heuristic** — prompts review but never fails by itself.

| Trigger / path | Owning artifact + gate | Execution constraint |
|---|---|---|
| Local, clear, low-risk; no override below | Quick brief; no artifact gate | Direct by default; manual Beads only when explicitly requested |
| Unclear/materially new product outcomes/actors or missing AC | PRD/new amendment + `prd-ready` | Do not design or implement until blocking product decisions resolve |
| New architecture/dependency or cross-module design ambiguity | Technical Design + `design-ready`; ADR for a durable decision | Direct only if delivery is one settled atom; otherwise use a plan |
| Public/consumed contract change | Technical Design + `design-ready` | Identify consumers, compatibility/deprecation and consumer/contract proof; direct only for one settled atom |
| Auth/authz/privilege/security boundary | Technical Design + `design-ready` | Settle policy, negative evidence and exact review/approval requirement before execution |
| Schema/data change | Technical Design + `design-ready` | Plan mandatory for backfill, cutover, cleanup, irreversible state or multiple deployment phases |
| Cross-repo/service/stack | Technical Design + `design-ready`, then Implementation Plan | Plan mandatory; explicit ownership, provider/consumer edge and isolated validation |
| Destructive data, weak rollback or coordinated rollout | Technical Design + `design-ready`, then Implementation Plan | Plan and containment mandatory; record R3 rehearsal selected/declined, owner, rationale and alternative evidence |
| Real prerequisite graph, multiple independently owned outcomes, multi-agent/session handoff, phased rollout, or explicit Beads policy | Implementation Plan + `plan-ready-for-beads` | Converter path mandatory; PASS activates/freezes the plan |
| Requirements/design unresolved | Owning PRD/Design gate | BLOCK conversion and implementation |
| Refactor | No PRD; Design only when a decision/compatibility seam is triggered | Quick brief for one settled local atom; plan only under plan triggers above |
| Hotfix | Incident tracking; skip PRD/design/plan unless stabilization exposes architectural work | Incident closure + mandatory post-mortem |
| Any completed path | Matching `feature-done` profile | Verify only profile/applicable evidence; do not invent absent artifacts |

Greenfield and brownfield are presets, not unconditional gate bundles. The table above overrides effort estimates and variant defaults.

## Persist the Routing Decision

Write this block (or the same values in one metadata field) into the first existing feature artifact or tracking item. Later artifacts link to this canonical owner rather than copying it. If that owner is frozen, persist a superseding decision in the approved delta/current tracking artifact and link both directions. Resume uses the latest dated decision; do not create a routing-only document.

```markdown
## Routing Decision
- Variant preset: lightweight | greenfield | brownfield | hotfix | refactor
- Triggered risks: <matrix rows or none>
- Required artifacts/gates: <list>
- Execution path: direct | manual tracking | plan → converter
- Exceptions: <none or owner/date/rationale>
- Decided: <YYYY-MM-DD — owner>
- Supersedes: <prior decision link or none>
```

## Avoid "gate theater"

A gate becomes theater when:
- Every gate passes but the actual artifact lacks quality → you're checking boxes, not evaluating.
- A gate fails but you still move to the next phase "because it's urgent" → the gate is meaningless, and trust erodes.

When you (the skill) evaluate a gate, evaluate **substance**, not just presence of a section. Examples:
- "Personas present" but the content is only "user" / "admin" — substantive fail.
- "AC present" but the AC is "feature works" — substantive fail.

If you find an artifact that meets format but lacks substance → tell the user and suggest improvements before moving phases.

## When the user wants to skip a gate

The user may say "skip the gate, I want to move on". Action:
1. **Clearly state** the risk of skipping the specific gate (1-2 sentences).
2. **Skip if the user still wants to** — it's their decision, not the skill's.
3. **Record** `Skipped/Exception`, rationale, decision owner, and date in the artifact revision history or bead description.

Do not report an exception as PASS. If skipping would force the converter to invent scope/design, do not invoke the converter; use direct/manual tracking or resolve the plan first.
