# Taking over a repository

A repository that was built before this skill reached it already holds documents, a
tracker and a history. Its documents are evidence of what was decided and built. Its
identifiers are cited in places the documents cannot reach: tracker items, commit
messages, code, other repositories, people's notes. Build the living set from that
evidence without breaking anything that already points into the repository.

## What stays as it is

- **Identifiers.** An identifier the tracker, a commit, the code or a test cites keeps its
  prefix and its number: `R-04` stays `R-04`, `ADR-003` stays `ADR-003`, `AC-03` stays
  `AC-03`. When the lint asks for another prefix or width, declare the old ones in
  `.docs-conventions.json` ("Project overrides" in the conventions); do not rewrite them.
  New work takes the conventions' identifiers.
- **Code.** Taking over the documents changes no code, comments included.
- **A feature still open in the tracker.** Its documents stay as they are, old format
  included, so the work in progress and the items that cite them still match. List its
  folder under `ignore_paths` until it closes; then fold it back like any other feature.
- **Files.** Move, rename and delete nothing. List each old document the living set
  replaces for the owner, with what replaced it; the owner decides whether it goes.
  Until then, a document under `docs/` gets `status: archived`, and one outside it stays
  as it is.

## Order

1. **Read everything** before writing: the documents, the tracker, the code and the git
   log. Tell closed features from open ones by the tracker, not by the documents'
   status. Where a document and the code disagree, the code is what runs: describe the
   code, and list the disagreement for the owner.
2. **Fold back the closed features one at a time** (`delivering-work`,
   `references/closing.md`, steps 2 to 4). Read all of a feature's documents in full
   first, its changes included: a rule can sit in any section, and an applied change
   replaces what the design chose. Archive the feature only when the living set holds
   every rule, change and term it carries: give each of its documents frontmatter with
   `status: archived` and change nothing else in them. Nobody reads an archived document
   for what is true now, so whatever the living set did not take from it is lost.

   Fold back only the features you can read in full in this session. Leave every other
   closed feature as it is, list its folder under `ignore_paths`, and give it a work item
   in the tracker (with none, a line in the roadmap): "Fold back FEAT-NNN into the living
   docs". The takeover is finished when none is left.
3. **Write the living set** from what steps 1 and 2 found. Every document starts
   `draft`, including one rebuilt from a document the previous owner accepted: the owner
   accepts the new text, not the old one. In the register, a decision the old documents
   record as taken goes under "In force" with a link to where it was recorded; one you
   inferred from code or notes goes under "Proposed".
4. **`AGENTS.md`** from the template. A process the old file described goes; each rule it
   carried moves to its home.
5. **Run the lint.** Fix what it reports in the living set. For an old document, archive
   it once the living set holds what it says, or else ignore it; never rewrite it to
   pass.
6. **Report** to the owner first what they must decide: the drafts to accept, the old
   documents to delete, each place where the documents and the code disagreed, and the
   open questions. Then the features still to fold back, if any.
