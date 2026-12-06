#!/usr/bin/env bash
# Link this checkout's skills into the local agent skill directories, for working on them.
# Each entry is a symlink into the repo, so an edit or a `git pull` takes effect at once.
# Users of the skills install the plugin instead (see README.md); this is for the maintainer.
#
#   scripts/link-skills.sh            link every skill outside deprecated/
#   scripts/link-skills.sh --dry-run  print what would change
#
# Skills in skills/deprecated/ are skipped, and a stale link to one of them is removed.
# A real directory (not a link) with the same name is left alone and reported:
# remove it yourself if it is an old copy from another source.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
DESTS=("$HOME/.claude/skills" "$HOME/.agents/skills")
DRY=0
[ "${1:-}" = "--dry-run" ] && DRY=1

run() { if [ "$DRY" = 1 ]; then echo "would: $*"; else "$@"; fi; }

names=(); srcs=()
while IFS= read -r -d '' skill_md; do
  src="$(dirname "$skill_md")"
  names+=("$(basename "$src")"); srcs+=("$src")
done < <(find "$REPO/skills" -name SKILL.md -not -path '*/deprecated/*' -print0 | sort -z)

deprecated=()
while IFS= read -r -d '' skill_md; do
  deprecated+=("$(basename "$(dirname "$skill_md")")")
done < <(find "$REPO/skills/deprecated" -name SKILL.md -print0 2>/dev/null)

for DEST in "${DESTS[@]}"; do
  if [ -L "$DEST" ]; then
    case "$(readlink -f "$DEST")" in
      "$REPO"|"$REPO"/*) echo "error: $DEST is a symlink into this repo; remove it and re-run" >&2; exit 1 ;;
    esac
  fi
  run mkdir -p "$DEST"

  for name in ${deprecated[@]+"${deprecated[@]}"}; do
    target="$DEST/$name"
    if [ -L "$target" ] && case "$(readlink -f "$target")" in "$REPO"/*) true ;; *) false ;; esac; then
      run rm "$target"; [ "$DRY" = 1 ] || echo "unlinked deprecated $name ($DEST)"
    fi
  done

  for i in "${!names[@]}"; do
    name="${names[$i]}"; src="${srcs[$i]}"; target="$DEST/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      echo "skip $name: $target is a real directory, not a link ($DEST)" >&2
      continue
    fi
    run ln -sfn "$src" "$target"; [ "$DRY" = 1 ] || echo "linked $name ($DEST)"
  done
done
