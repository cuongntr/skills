# Evidence block

Plain text, so it fits a comment in any tracker. With no tracker, append each block
with `python3 scripts/work_items.py log <plan.md> WP-003 --file <block.txt>`. Fill in
every line; write `n/a` with a reason rather than leaving one out.

## Handing back

```
ITEM: FEAT-012/WP-003
RESULT: ready for check | ready to accept | blocked
COMMIT: <sha>
TREE: <output of: git rev-parse HEAD^{tree}>
VERIFIED: <tier: scoped | full> — <exact command> — <pass | fail> — <duration>
ACCEPTANCE:
  AC-007 — pass — <test name, command output, or what was observed>
           seen failing: <before the change | with the change reverted | n/a, not a test>
  AC-008 — pass — …
OUTSIDE THE PACKAGE: <files or behaviour touched that the package did not name, or none>
DECISIONS: <local choices worth knowing about; structural ones go back as BLOCK, not here>
NOT DONE: <anything in the package left out, and why, or none>
RISK ACCEPTED: <each finding left open, and who accepted it, or none>
```

## Checking

```
ITEM: FEAT-012/WP-003
CHECK: PASS | SEND BACK
ROUND: <1 | n: the findings of round n-1 and the diff since tree <hash>>
BY: <model / harness / session; must not be the implementer's>
TREE: <the tree checked; say whether the recorded verification was reused>
RAN: <what you ran beyond the recorded verification>
FINDINGS:
  1. <where> — <what is wrong> — <what it causes> — <the fix> — <breaks: AC-NNN | design § <section> | invariant N | beyond the package>
CAUSE: <only on SEND BACK: missing-context | spec-error | code-error | environment>
```

## Blocking

```
ITEM: FEAT-012/WP-003
RESULT: blocked
CAUSE: missing-context | spec-error | code-error | environment
NEEDS: <the exact question or thing missing>
FROM: <who can supply it>
FOUND: <the contradiction or gap, with file and line where there is one>
```

## Closing

One line on the item, at most 300 characters, plus the handing-back block above as its
comment (with no tracker, in the log):

```
done — <commit> — <tier> verification pass at tree <hash> — check: <PASS by … | not required>
```
