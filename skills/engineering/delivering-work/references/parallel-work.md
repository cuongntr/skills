# Several items at once

Items with no dependency between them may be in progress together. Then:

- Each item has its own working tree and branch, started from the integration branch
  once its dependencies are integrated there. Two implementers in one working tree
  make the tree hash and every check result unattributable.
- An item is claimed, which sets it to `doing`, when it is picked: before preflight,
  not at GO, and where every implementer reads status from
  ([trackers.md](trackers.md)). If the claim shows someone else has it, take the next
  one.
- Changes to `plan.md` (a SPLIT, an added package) are made on the integration branch
  by whoever accepts work, not on an item's branch.
