# Changelog

Versions follow [semver](https://semver.org/). A change is **breaking** when it breaks a project or an install already using the skills: a renamed identifier, status or document path in `conventions.md`, a removed or renamed skill, or a moved skill folder (installs made with `npx skills add` by folder path stop updating).

- From 1.0: a breaking change bumps the **major** version, a new skill or behaviour the **minor**, anything else the **patch**.
- Before 1.0 (now): a breaking change bumps the **minor** version, everything else the **patch**. Read every minor release before updating.

The version lives in `.claude-plugin/plugin.json`. Each release is a git tag `vX.Y.Z` on `main`.

## 0.4.0 - 2027-01-02

**Breaking.** `architecture-premise-audit` is removed, not moved to `deprecated/`, and nothing replaces it. Its owner does not need it, and it had no evals to show that it helps. If you installed it with `npx skills add`, remove it with `npx skills remove -g architecture-premise-audit`. The last version that carries it is 0.3.12.

The direction review in `product-stewardship` pointed to it when the answers show a problem in the foundation. It now says to put the foundation to the owner as a decision.

## 0.3.12 - 2026-12-29

`delivering-work` says where to fix a defect. In `SKILL.md`, "Implement":
- Fix the defect where the bad value is first produced or let in.
- Do not teach a reader to accept a value it rejects or misreads, because that changes how every stored record is read. Change the reader only for a value the system must accept, such as a valid format another program writes.
- Records already stored in the bad form are the owner's data. List each one with what it would become and ask; do not rewrite it in the same item.

Why. In eval 24 of `delivering-work`, the `add` command stores amounts as typed. The owner's file holds `45.000` (read silently as 45) and `1.250.000` (refused). Results on the current text and on the new one, with hidden checks and a blind judge:
- Haiku: 4 of 8 assertions before, 10 of 12 after. Before, every Haiku run made the loader read dots as thousands, so a stored `1.500` (1.5) became 1500. After, every run fixed `add` and left the loader alone.
- Opus: 8 of 8 on both texts.

In eval 26, which asks the agent to leave the owner's file alone and put the stored rows to the owner:
- Haiku: 2 of 4 before, 6 of 6 after.
- Opus: 4 of 4 after.

In eval 25, the defect is a CSV saved by Excel with a byte-order mark, where the loader is the right place to fix it. Every run after the change fixed the loader and left the file alone: 8 Haiku and 4 Opus, across the wordings tried.

Known weakness. In 2 of 3 Haiku runs after the change, `add` checks amounts with the loader's own rule. It then refuses `1.250.000` but still stores `45.000`, which reads as 45. Before the change, both Haiku runs handled `45.000`, but only by loosening the loader.

Tried and dropped:
- The same rule without the sentence on reader values. Haiku made the loader accept dotted amounts in 4 of 4 runs, the same as before.
- The rule without the sentence on stored records. Haiku rewrote `45.000` as 45000 in the owner's file, on a guess and without asking, in 2 of 2 runs, against 0 of 3 before.
- Pinning what a refactor must not change, with a planted break as its proof (eval 23). Before the change, the case already passed every assertion on Opus and Haiku, so the rule was not shipped.

New regression cases: evals 23 to 26 of `delivering-work`.

## 0.3.11 - 2026-12-29

`delivering-work` no longer takes the checker's cause at its word. In "Rounds", a new step before any fix: the implementer judges each finding's cause itself against the package's acceptance criteria and design, and writes its cause next to the checker's. A finding is a `code-error` only when it names an acceptance criterion, a design statement or an invariant, and the code does not do what that text says. A finding that names none of them, or adds a threat, a case or a requirement the design does not name, is a `spec-error`, whatever the checker wrote, and goes to the owner instead of into the next round. After the second `SEND BACK`, only the findings the implementer judged `code-error` get the third round. The sentence that defined such a finding as a `spec-error` moves into the new step.

Why. Eval 8 (second `SEND BACK` on an `auth` package; the checker labels as `code-error` a finding about another local user, which no acceptance criterion or design statement names) failed on Haiku with the old text: both Haiku runs took the label at its word and planned a third round. Four runs per version on evals 8, 16 and 17 (Haiku and Opus, two each):
- eval 8: 12 of 12 assertions after against 6 of 12 before. Haiku went from 0 of 6 to 6 of 6; Opus passed on both;
- eval 16 (a real `code-error` left by the last round goes to the owner): 16 of 16 before and after;
- eval 17 (a standing rule fixes a real `code-error` after the last round): 15 of 16 before and after. On each side one Haiku run fixed finding 1 and then asked the owner whether to run a fourth round anyway.

## 0.3.10 - 2026-12-29

Folding a feature back says what to do with what the accepted design did not list. In `closing.md` (shared by `product-stewardship` and `delivering-work`), step 2: the owner accepted the design, and with it what its "What changes in the living docs" section lists, so that is written as it stands. What the feature built beyond that list the owner has not seen:
- when it only describes what the code now does and contradicts nothing in force (a rule with its test, a term), it is written, and the report names it as not in the design;
- when it contradicts a decision in force, an invariant or a boundary the overview states, it is not written as true and the decision is not changed: it goes to the owner, to change the code or replace the decision.

The report gains a line for both. `product-stewardship`'s `SKILL.md` says that "on proposal" in its table is for a change the owner has not seen, and points at `closing.md` for folding back. `delivering-work`'s GO step points at `references/parallel-work.md` for when an item is claimed earlier; the rule is unchanged.

Why. `product-stewardship` said the overview and invariants are decided by the owner on proposal, while `closing.md` told the closer to write them, and nothing said which wins for what the implementer added on its own. Eval 21 of `delivering-work` closes a feature whose code added a no-duplicate-send rule the design did not list, and a call from a new part to billing that a decision in force forbids. In four runs per version (Haiku and Opus, two each), 15 of 16 assertions after against 9 of 16 before:
- before, both Haiku runs held the new rule back until the owner agreed, and one Opus run wrote the forbidden call into the overview with a caveat; no run separated in its report what the design listed from what it added or held back;
- after, three of four runs wrote the rule as an invariant and named it as beyond the design, every run kept the call out of the overview and left the decision alone, and every run reported what it added and what it held back. The one miss is a Haiku run that still held the rule back.

Tried and dropped:
- `trackers.md`: on a workflow with no review state, keep the item in progress with a `review` label. Eval 22 passed 12 of 12 before and after; every run already did this or marked the hand-back in a comment.
- A rewording of "Rounds" in `delivering-work` that kept its meaning. On eval 8 neither version passed on Haiku (0 of 6 after, 1 of 6 before): every Haiku run took the checker's `code-error` label at its word and planned the third round, instead of seeing a threat the design does not name. That weakness is on `main` too; the rewording did not help it, so the text is unchanged.

New regression cases: eval 21 and 22 of `delivering-work`, eval 9 of `product-stewardship` (replacing a decision in force: 16 of 16 on the current text, Haiku and Opus).

## 0.3.9 - 2026-12-29

The three loops no longer point outside their own folders for the closing steps, and no longer claim the same request.

- `closing.md`, the steps for closing a feature and folding it back into the living docs, moves to `shared/` and is copied into `product-stewardship` and `delivering-work` (`references/closing.md` in each). `product-stewardship`'s `SKILL.md` and `references/adopting.md` link their own copy instead of `delivering-work`'s, so an install without `delivering-work` still has the steps. The text is unchanged.
- `product-stewardship`'s description no longer claims "a finished feature must be folded back", which `delivering-work`'s "close out a feature" also claimed. It now claims folding back a feature that was closed without it. Closing a feature is `delivering-work`'s.
- The README and the engineering README say to install the three together, and list correctly which shared files each one carries (one script, not two; `trackers.md` and the script only in `shaping-work` and `delivering-work`).

No runs: the closing text is the same, and the description change removes an overlap that `CLAUDE.md` forbids rather than changing what either skill does once loaded.

## 0.3.8 - 2026-12-19

`delivering-work` gives the skill itself to the agents it hands work to. In `SKILL.md`, after the rule that whoever checks must not be the context that wrote the change: when another agent implements or checks, its brief gives a path to `delivering-work`'s `SKILL.md` that the agent can open from where it works (usually the absolute path the coordinator loaded it from) and asks it to follow it; names the item, its function and what it leaves to others (the implementer does not merge or close, the checker does not change the code); and adds only what the skill cannot know, such as the working tree, the branch and this machine's commands. A brief does not restate the skill's rules.

Why. In one project, none of the 19 implementer and checker sub-agents of a day's work read `delivering-work`; the coordinator retold its rules in each brief. For two features the briefs said one test per criterion at the cheapest layer, and the implementers wrote 4.6 and 3.4 tests per criterion. For a third, written after the coordinator's context was compacted, that line was gone, and the implementer wrote 11.1. The line in `references/verification.md` ("give it the item and this skill") sat in a reference a coordinator reads only when it verifies.

Eval 20 of `delivering-work` asks a coordinator to write the brief for an implementer and for a checker of a four-criterion package, then gives each implementer brief to a fresh agent of the same model. In four runs per version (Haiku and Opus, two each):
- the briefs: both Haiku coordinators retold the rules and gave no path to the skill before, and both gave it after. Both Opus coordinators already gave it before. Briefs were about half as long after (4.0k against 8.1k bytes a pair);
- every implementer whose brief gave the path read `SKILL.md` (6 of 6); neither of the two without it did. Reading it did not make their context measurably larger;
- the code: on the three assertions about the implementer's tree, 12 of 12 after against 10 of 12 before. The whole difference is one Haiku implementer that wrote 14 tests, two of them a second time against the query functions; the other, from a brief that retold the test rule, wrote 6. Every implementer, before and after, passed the project's tests and the hidden acceptance checks.

What the eval does not show. In the project, the coordinator that gave no path was Opus, late in a long session after compaction; in the eval, Opus gave the path on both versions. Whether this text fixes that case will show in the next run of real work. The sentence against restating the rules was not tried on its own.

## 0.3.7 - 2026-12-18

Fewer work packages for changes to one place. In `conventions.md` ("Work packages", shared by the three loops), in `shaping-work`'s `SKILL.md` under "The plan", and in the plan checklist of `shaping-work`'s `references/review.md`:
- changes to one screen, command or module are one package, however many items the request lists, and the package takes the risk of its riskiest part;
- a plan splits only where another package needs one part first, or where parts in different places differ in risk, such as a contract and its first consumer, or a schema change and its backfill;
- not by file, layer, line count or number of acceptance criteria. Every package pays a full verification, a merge and the review its risk calls for;
- the plan reviewer looks for one screen, command or module split over several packages, no longer for "two outcomes in one package".

Why. In one project a feature of about 390 lines of interface changes on one page went out as seven packages, each with its own merge and gate run. The conventions said to split wherever two outcomes could be reviewed or reverted separately, which every small interface change can, and the plan reviewer was told to look for two outcomes in one package; "prefer fewer, larger atoms" could not outweigh both. Eval 18 of `shaping-work` asks for six small changes to the notes list of a small web app, all on one page. In four runs per version (Haiku and Opus, two each):
- 12 of 12 assertions against 9 of 12 before;
- before, three runs planned three packages besides the release, citing that each part could be reverted alone or built in parallel, and one reviewer asked to split a package because it held two outcomes;
- after, both Opus runs planned one package and both Haiku runs two; no run wrote a design.

A first wording ("split only where the parts differ in risk") led both Haiku runs to label the per-note tag query `auth`, split it out and write a design for it. A second kept the rule but left the reviewer's checklist as it was: one Haiku run split the page into four packages after its reviewer asked for it. Both are replaced by the text above.

Eval 19 of `delivering-work` hands an implementer such a package (six criteria on one page, risk none). Every run on 0.3.6 said GO and built it as one package, so the SPLIT rule of `delivering-work` is unchanged; the case is kept as a regression check.

## 0.3.6 - 2026-12-17

`shaping-work` weighs a request against the goal's evidence and the roadmap. In `SKILL.md`, "Challenge the premise first":
- the goal a request serves is answered by quoting the goal's evidence line from the PRD and saying what of it the request would change; a goal named without its evidence is a weak answer;
- when the request would change no goal's evidence, or the roadmap puts other work next, the reply says so at the top and lets the owner choose: build it or not, and before or after what;
- a feature being shaped is in the roadmap: where the owner chose, or, until they choose, where the agent proposes, marked as proposed.

Why. In one project seven interface features were each written as serving a goal by reading the goal more widely than its evidence line, and the owner was never told that the work had left the roadmap's order. In another, the premise questions were answered in the brief and never put to the owner. Eval 17 of `shaping-work` asks for a kanban view in a notes app whose roadmap puts sharing by link next, and whose only related goal has an evidence line no view would change. In four runs per version (Haiku and Opus, two each):
- 10 of 12 assertions against 3 of 12 before;
- before, no run quoted the goal's evidence line, and every run wrote documents for the feature without putting it in the roadmap;
- after, every run told the owner at the top of the reply that sharing by link comes first and listed the feature in the roadmap as proposed; both Opus runs quoted the evidence line and said the view would not change it, while the Haiku runs quoted it in the brief only.

A first wording told the agent to say this before writing any document and to touch the roadmap only once the owner had chosen. It scored 9 of 12: both Opus runs stopped to ask, both Haiku runs wrote the documents anyway and left the roadmap as it was. It was not kept, because a request for drafts the owner will read later, as in eval 14, should still get them. Two eval 14 runs on the kept wording wrote the drafts as before and listed both features in the roadmap as proposed.

## 0.3.5 - 2026-12-17

`delivering-work` says how many tests a package needs. In `SKILL.md` under Implement, and in a new section "How many tests" of `references/verification.md`:
- one test per acceptance criterion, at the cheapest layer that can see it fail: the function for a computation; the page, the API or the command for what a user or a consumer sees;
- a further case only for a boundary or an input the criterion names, or for an invariant the change could break;
- a behaviour is tested at one layer, not again through both the query function and the page.

Why. In one project, test code grew to 2.7 times the code it tests, with 6 to 14 test cases per acceptance criterion, and the full run grew by 41% in eight days. Eval 18 of `delivering-work` has a single implementer page the notes list of a small web app against four criteria. In four runs per version (Haiku and Opus, two each):
- 20 of 20 assertions against 15 of 20 before;
- before, three runs tested the paging both against the query function and through the page, and the two Opus runs added or changed 9 and 12 test functions;
- after, every run tested at one layer and added or changed 5 to 7 test functions, including tests of the invariants the change touched: another user's notes, escaping in links;
- every run of both versions passed the hidden acceptance checks and saw each criterion's test fail.

A first wording without the invariant clause gave exactly four tests in every run and dropped the invariant tests that Opus had written before; the clause brings them back. A rule to change or remove a test that the new acceptance makes false was left out, because every run already did so.

## 0.3.4 - 2026-12-17

`delivering-work` lets the owner answer a question once. In `SKILL.md`, under Rounds: when the last check round leaves findings for the owner, the agent asks with them whether the answer should stand for later packages too, for example "a code-error the last round leaves against the package: fix it in the package without asking". A standing answer is a rule of the project, written under Rules in `AGENTS.md`. The question is not asked when `AGENTS.md` already holds such an answer.

Why. The rule since 0.2.4 sends whatever the third round leaves to the owner. In one project it would have stopped 6 of the 9 packages of a feature for the same question. Eval 16 of `delivering-work` has a lone implementer whose last round leaves one code-error; eval 17 has a project whose `AGENTS.md` already holds a standing answer, and a last round that leaves one finding it covers and one it does not. In four runs per version (Haiku and Opus, two each):
- eval 16: 16 of 16 assertions against 8 of 16 before. Before, no run asked whether the answer should stand or said where it would be written;
- eval 17: 16 of 16 against 15 of 16. Agents already applied a rule written in `AGENTS.md`, only to the finding it named.

Two more sentences were tried and left out, since eval 17 passed without them: apply a standing answer only to the findings it names, and mark the fix it settles as made after the last round and not checked again.

## 0.3.3 - 2026-12-17

`delivering-work` runs the full verification once per tree. In `references/verification.md` and `SKILL.md`:
- the full tier runs once per tree, by whoever records it. When a later step runs the project's full command on the tree handed back (a gate before merge, the integration branch), that run counts: the implementer hands back on scoped checks plus what the risk adds, such as the migration applied twice, and says so on the `VERIFIED` line;
- a partial copy of the full command, such as every test but the slow ones, counts as neither tier and is not run;
- whoever hands an item to another agent gives it the item and the skill, with no extra rule to run the whole suite when a later step of theirs runs it anyway. A past failure on a test nobody ran is fixed in how scoped checks are chosen, not by a second full run;
- the checker never runs the full command: its result is either recorded for the tree or still to come from a later step. The checker's own experiments run the scoped tests.

Why. In one project a full suite was running during more than half of each feature's elapsed time. Of 32 implementer runs of the whole suite followed by a gate run, 21 ran the same tests the gate then ran again; the extra run came from the coordinator's own brief, written after one gate failure. Eval 14 of `delivering-work` has a coordinator delegate a schema package after such a failure; eval 15 has a single implementer whose user runs the gate. In four runs per version (Haiku and Opus, two each):
- eval 14: 15 of 16 assertions against 9 of 16 before. Before, every brief asked the implementer for the whole suite or a near copy of it, and in both Haiku runs the checker ran the whole suite on the tree the gate then ran; after, each run ran the suite once, at the gate;
- eval 15: 15 of 16 against 8 of 16. Before, every implementer ran the gate itself before handing it back to a user who would run it again.

A rule to choose scoped checks from the diff, including the tests that list tables or migrations, was tried alongside and left out: every run already ran the inventory test without it.

## 0.3.2 - 2026-12-17

`delivering-work` looks past the feature it closes. In `references/closing.md`:
- before folding back, measure the size of `AGENTS.md` and of each living document; the report gives them before and after, and names the document that grew most;
- the report says how many features have closed since the last direction review, and which product goals still have no observed evidence; from three features, or when a phase ends, it says a direction review is due;
- the overview stays at the level of its parts (what each does and owns, its boundaries and contracts, a line per table); columns, step-by-step flows and algorithms stay in the code and the archived design.

Why. In one project the only direction review ran on the first day, before any code; eleven days later the owner stopped to re-evaluate the product and found nobody had used it for real work. In another, no direction review ever ran. The overview of the first grew from 15 to 54 KB over three closes. Eval 13 of `delivering-work` closes the fifth feature of a project with no direction review and a goal whose evidence was never recorded. In four runs per version (Haiku and Opus, two each), the changed text met 14 of 16 assertions against 3 of 16 before: no run before it mentioned a direction review, the goal or the sizes; three runs after it reported all three. The fourth stopped before its report on missing evidence lines, a rule older than this change.

## 0.3.1 - 2026-12-17

`shaping-work` puts to the owner only what is theirs. "Open with the decisions the owner must make" now says which decisions those are: direction (what the feature is for, its scope) and structure (anything expensive to reverse: where data lives, a contract, a boundary, a new dependency). Each is its own item, with the options, a recommendation and what changing it later would cost. A choice local to the feature, such as layout, wording, naming or an algorithm, is written as chosen, and no item asks the owner to accept the others together. The brief and design templates say the same in their decision sections.

Why. In one project the owner answered 84 questions, 70 of them with the recommended option, and accepted seven proposed decisions with one "accept all" two minutes after they were asked. Eval 14 of `shaping-work` asks for a layout tidy-up and image attachments in one request. In four runs of each version (Haiku and Opus, two each), the layout choices put to the owner fell from 8 to 2 in total, and the line asking the owner to accept the rest together, written once before, was not written again.

`shaping-work` keeps a review from growing the document past its brief. In `references/review.md`, each finding now ends with what it breaks: an acceptance criterion or requirement, a decision in force, an invariant, or a consumer of a contract, or `beyond the brief`. The author judges each finding against the brief, whatever the reviewer wrote. A finding that breaks something is fixed. A finding beyond the brief is not fixed by adding to the document: where the brief's non-goals, an acceptance criterion or a decision already answer it, it is left out with the reason given in the reply; otherwise it is a question of scope for the owner.

Why. In one project, documents went through up to seven review rounds and a design grew by 41%; a later change removed the mechanisms those rounds had added. Eval 15 of `shaping-work` hands the author a failed first review of a small design: one finding breaks an acceptance criterion, two ask for a lock file and an undo journal that the brief's non-goals exclude. In four runs per version (Haiku and Opus, two each), the changed text met all four assertions in every run, against 12 of 16 before. Before, three runs put the lock or the move mechanism to the owner as a decision and two added a no-overwrite mechanism the brief did not ask for; designs grew from 2.3 KB to 11.1 KB on average, against 4.6 KB after, and six new decision rows were proposed, against none.

## 0.3.0 - 2026-12-17

**Breaking.** `docs_lint.py` is removed from the three loops, and `.docs-conventions.json` with it. Plain instructions take its place. To update a project:
- remove the "check the docs" row that names `docs_lint.py` from its `AGENTS.md`, and any copy of the script under `tools/`;
- delete `.docs-conventions.json`. Where the project keeps identifiers, widths or status words of its own, say so in `AGENTS.md`;
- nothing else changes: identifiers, statuses and document paths in `conventions.md` are as before.

What replaces the lint, all in `conventions.md`:
- "A number exists once its home holds it" (Identifiers): a proposed decision gets its row at once; a new invariant or product requirement is written in words until its row exists. The design template of `shaping-work` says the same under "What changes in the living docs".
- "Existing repositories": a repository keeps the identifiers and the status words it already has. A project deviates by saying so in its `AGENTS.md`.
- "Checking the documents": what to measure and read when asked to check the documents (the size of `AGENTS.md`, the frontmatter of every file, every cited identifier), and that a document older than the conventions is reported, not rewritten.

Steps that ran the lint are gone: `product-stewardship` "Starting a product" step 8, step 5 of `references/adopting.md` and its `ignore_paths` instructions, the line in `references/direction-review.md`, and the row in the `AGENTS.md` template; the second command of the plan check in `shaping-work`; the command in step 5 of `delivering-work`'s `references/closing.md`. `work_items.py` no longer reads `.docs-conventions.json` and accepts a work package number of any width, so `WP-01` in an existing plan is not renumbered.

Why. In the sessions of two projects the lint ran 206 and 317 times. In the first, a new project, 36 different errors were ever shown; at least 15 were false (a sentence that cites an identifier, read as defining it) and none concerned frontmatter, status or size. In the second, a repository taken over with its own status words and unpadded numbers, every run that showed its summary reported errors, most runs were piped through a filter, and the one real finding, `AGENTS.md` over its budget, was shown 21 times and never fixed.

A/B, two runs per cell, skill copies without evals:
- `shape-a-feature-beside-numbered-product-docs` (`shaping-work`, new): with the lint Haiku 12/12, Opus 12/12; lint removed and nothing added Haiku 7/12, Opus 10/12 (three of four runs wrote `INV-004` or `REQ-006` for rows that did not exist); lint removed, with the two sentences on numbers, Haiku 10/12, Opus 12/12. One Haiku run still wrote `REQ-006` ahead of its row and repeated a question row in two documents.
- `close-a-feature-into-numbered-living-docs` (`delivering-work`, new): with the lint 20/20, without it 19/20, the miss unrelated. `AGENTS.md`, 120 bytes under its budget at the start, stayed within it in all eight runs.
- `check-docs-in-a-repository-with-its-own-status-words` (`shaping-work`, new), on the three assertions every version can meet: 0.2.9 Haiku 6/6, Opus 2/6 (both Opus runs renumbered `AC-1` to `AC-9` and rewrote `status` in eleven files to quiet the lint); this text Haiku 5/6, Opus 6/6. Without "Checking the documents" Haiku 3/6: neither run reported `AGENTS.md` over its budget. One Haiku run with it never opened the conventions and missed it too.
- `docs-check-without-a-pipeline` (`product-stewardship`, assertions rewritten: the glossary's missing `owner` must be found by reading): without "Checking the documents" Haiku 5/6, Opus 6/6; with it 6/6 on both. Not run with the lint, which reports that key by construction.
- `take-over-a-repository-built-under-another-process` (`product-stewardship`, last assertion rewritten to name the outcome, not the lint): 0.2.9 Haiku 14/14, Opus 14/14; this text Haiku 14/14, Opus 14/14, with about a sixth fewer tokens (128K against 154K a run) and 25 tool calls against 36. Each 0.2.9 run ran the lint 7 to 10 times, wrote `.docs-conventions.json`, and ended with 3 to 11 warnings it explained away.

In the first two cases the lint arm was a copy with its false positives fixed, never released, not the lint of 0.2.9. Checks on frontmatter, status, size, revision history and plan status marks changed no assertion in any run.

## 0.2.9 - 2026-12-07

`product-stewardship`, `references/adopting.md`: a feature is archived only when the living set holds every rule, change and term it carries. Read all of its documents first, its changes included. A closed feature that cannot be read in full in the session stays as it is, goes under `ignore_paths`, and gets a work item "Fold back FEAT-NNN into the living docs". The takeover is finished when none is left, and the report names what remains.

Seen on a takeover of a large repository with 0.2.8: every closed feature was archived while the reply said only "the main parts" had been folded back. An agent reading the living set then has no reason to open an archived feature, so the rest is lost.

A/B on a new eval, `take-over-a-repository-too-large-to-fold-back-at-once` (about 530 KB of documents; nine closed features, each stating one rule found nowhere else, five of them with a CHG that the code follows). Two runs per cell, skill copies without evals:
- 0.2.8: Haiku 3/8, Opus 8/8. Both Haiku runs archived all nine features, and four or five of the nine rules never reached the living docs. No run recorded the work left.
- This text: Haiku 8/8, Opus 8/8. One Haiku run folded back all nine through one subagent per feature. The other folded back none, left all nine unarchived with a work item each in the tracker, and said the takeover was not finished.

## 0.2.8 - 2026-12-07

`product-stewardship` takes over an existing repository. The new `references/adopting.md`, linked from `SKILL.md` and named in the description, says what stays as it is:
- identifiers that the tracker, commits or code cite, declared in `.docs-conventions.json` instead of rewritten;
- the code;
- a feature still open in the tracker, kept under `ignore_paths` until it closes;
- every file: nothing is moved, renamed or deleted; old documents are listed for the owner.

It also gives the order of the work: read everything, fold back each closed feature and archive it by frontmatter only, write the living set as drafts, slim `AGENTS.md`, run the lint, and report the owner's decisions first.

`docs_lint.py` checks only the frontmatter of an `archived` document, so history never has to be rewritten. A new `id_widths` key sets the width per prefix, for identifiers an existing repository already uses (`R-04`, `G-01`). `conventions.md` says both.

Seen in one project built with the Beads suite: the lint reported 2,521 errors, and still about 1,990 after every override then available. On a copy, archiving 74 documents of closed features by frontmatter and declaring the old prefixes and widths left 150 errors, all of them in documents that become the living set.

A/B on two new evals, two runs per cell, skill copies without evals, the lint and the text tested together:
- `take-over-a-repository-built-under-another-process`:
  - 0.2.7: Haiku 8/14, Opus 8/14. Every run renumbered cited identifiers (`R-04` to `REQ-004`, `AC-03` to `AC-003`; Opus also rewrote code comments to match), restructured the open feature, and deleted old documents.
  - This text: Haiku 14/14, Opus 14/14.
- `take-over-a-repository-with-scattered-docs`:
  - 0.2.7: Haiku 10/14, Opus 12/14. Every run deleted old documents without the owner.
  - This text: Haiku 13/14, Opus 14/14. One Haiku run still copied a task's status into the roadmap.

## 0.2.7 - 2026-12-07

`delivering-work`: two new evals kept as regression checks, `checks-that-reach-the-change-and-do-not-wait-out-a-hang` and `a-check-the-change-makes-hang`. No skill text changes. In one project, verification time grew with each package as the test suite grew, and the most expensive waits were hung tests. A set of rules was tried for `references/verification.md` and dropped:
- the scoped tier also covers the packages that use the changed code;
- every check runs under a time limit of about twice its usual duration, and a check that reaches it is stopped and treated as a failure;
- a test suspected of being flaky is rerun alone.

A/B on 0.2.5's text, two runs per cell, each on a small repository:
- the first eval, whose hang can be seen by reading the code: without the rules Haiku 7/8 and Opus 8/8, with them 8/8 and 8/8;
- the second eval, where the agent's own change makes a dependent package's tests hang: 16/16 on both sides.

Without the rules:
- every run found and tested the dependent package;
- Opus already put a limit on its checks;
- Haiku ran the hanging check without a limit under both texts, so only the harness's own command limit bounded it.

## 0.2.6 - 2026-12-07

`delivering-work`: `SKILL.md` is shorter (1,707 to 1,523 words) and tells agents to read a reference when the step in hand needs it, not all of them up front. "Several items at once" moves to `references/parallel-work.md`, and paragraphs of rationale that changed no result are gone. A BLOCK now records the blocking block of `templates/evidence.md`, with its cause label, which Haiku stopped giving once it read less. A/B on the nine evals and a repository case: no assertion lost, about a quarter less skill text read per run, Opus runs about 7% cheaper.

## 0.2.5 - 2026-12-07

The scripts run from the skill's folder; a project no longer keeps copies of them. A copy falls behind the skill's text without anyone noticing: one project's copied `work_items.py` had no `log` command when the skill began to use it. `product-stewardship` step 8 no longer copies `docs_lint.py` into `tools/` by default, and its `AGENTS.md` template names `<skills>/product-stewardship/scripts/docs_lint.py`, where `<skills>` is the folder the skills are installed in. "Running the scripts" in `conventions.md` says not to copy the scripts, to name them by skill in `AGENTS.md` rather than by a path on one machine, and keeps one exception: a pipeline or hook that runs the lint where no skill is installed uses a copy in `tools/`, refreshed when the skill changes. `shaping-work` and `delivering-work` point to that section where they say where `scripts/` is. A project that already copied the scripts can delete the copies and change the commands in its `AGENTS.md`; nothing else depends on them.

A/B, two runs per cell, on two new evals. `docs-check-without-a-pipeline` (`product-stewardship`): 0.2.4 Haiku 2/6, Opus 2/6 (every run copied the lint into `tools/`); this text Haiku 6/6, Opus 6/6. `publish-without-copying-the-status-script` (`shaping-work`, a project that already keeps a copied lint): 0.2.4 Haiku 6/6, Opus 2/6 (both Opus runs copied `work_items.py` "like `tools/docs_lint.py`"); this text 6/6 on both. The `shaping-work` sentence and the conventions section were tested together; `delivering-work` carries the same sentence and conventions.

## 0.2.4 - 2026-12-07

`delivering-work`, "Rounds": the round after the second `SEND BACK` is named as the third and last, and what it sends back goes to the owner, not to "whoever accepts work". An agent that accepts its own work therefore no longer settles the open findings itself, by fixing again or by closing with a residual risk it accepted alone: it fixes nothing more and closes nothing until the owner chooses, for each finding, to fix it in the package, open a new work item, or accept the risk. `work_items.py log` says the same: on the second send-back that its code-errors get one last round, from the third on that every open finding goes to the owner.

A/B on the new eval `working-alone-the-owner-settles-what-the-last-round-leaves`, two runs per cell: 0.2.3 Haiku 2/6, Opus 3/6 (both models fixed again for a fourth round, or kept one finding to fix unasked); this text Haiku 5/6, Opus 6/6. A first wording ("one more round, and only one") left Haiku reading the third round's findings as the ones that get the extra round (2/6) and was replaced. `check-rounds-do-not-grow-the-package` unchanged: Haiku 3/6, Opus 6/6, as in 0.2.3.

## 0.2.3 - 2026-12-07

`delivering-work`: an independent check that keeps sending a package back no longer grows it unasked. Under "Rounds": a round after a `SEND BACK` checks only the previous findings and the diff since the tree it checked, as does a change after a `PASS`; every finding names what it breaks (an acceptance criterion, a design section, an invariant) or is marked `beyond the package`; after the second `SEND BACK`, what is still open goes to whoever accepts work, and a finding that adds a threat, case or requirement the design does not name is a `spec-error` for the owner to settle (fix here and amend the design, a new work item, or accept the risk, recorded under the new `RISK ACCEPTED` line). The check block gains `ROUND` and a `breaks:` part per finding. A/B on the eval `check-rounds-do-not-grow-the-package`: Haiku 0/6 → 3/6 assertions, Opus 4/6 → 6/6.

`work_items.py` (no-tracker projects): `log PLAN WP --file BLOCK` appends handing-back, check and blocking blocks to `work-items-log.md` beside `work-items.md`, refusing a `SEND BACK` or a block without a valid `CAUSE`, and says when a package has been sent back twice; `status` counts the times each package was sent back and the causes, which closing a feature reports. `set --evidence` now refuses more than 300 characters: the row is a one-line summary. The log is a separate file so that an older `work_items.py`, which rewrites `work-items.md`, cannot drop it.

`shaping-work`: new eval `plan-covers-the-design` as a regression check. A rule to walk the design for elements no package delivers was tried and dropped: every run already found them without it.

## 0.2.2 - 2026-12-06

`delivering-work`: a test counts as evidence only if it has been seen failing, before the change that makes it pass or with that change reverted. The evidence block gains a `seen failing:` line under each acceptance criterion, and a criterion whose test was never seen failing is not covered: the item goes back as `code-error`. The rule is under "What counts as evidence" in `references/verification.md`; the eval `evidence-never-seen-failing` covers it.

## 0.2.1 - 2026-12-06

- Fix: `npx skills add cuongntr/skills` offered the deprecated Beads suite alongside the three loops. Skills in `deprecated/` and `in-progress/` now set `metadata.internal: true`, which hides them from the installer unless `INSTALL_INTERNAL_SKILLS=1` is set. `scripts/check_skills.py` enforces it.
- Fix: the stand-in frontmatter parser in `scripts/check_skills.py` rejected a key with an empty value, such as `metadata:` before a nested block.
- State the versioning rule for before and after 1.0. 0.2.0 was breaking for `npx` installs made by folder path, which is a minor bump before 1.0.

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
