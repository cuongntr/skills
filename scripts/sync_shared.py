#!/usr/bin/env python3
"""Copy the files under shared/ into each skill that uses them.

A skill is installed as a self-contained folder, so shared files are copied, not linked.
Edit only under shared/, then run this. `--check` exits 1 if any copy has drifted.

  python3 scripts/sync_shared.py          copy
  python3 scripts/sync_shared.py --check  verify (use before a commit or in CI)
"""
import filecmp
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUP = "skills/engineering"
SKILLS = ["product-stewardship", "shaping-work", "delivering-work"]
# shared path -> (path inside each skill, skills that receive it)
MAP = {
    "shared/conventions.md": ("references/conventions.md", SKILLS),
    "shared/closing.md": ("references/closing.md", ["product-stewardship", "delivering-work"]),
    "shared/trackers.md": ("references/trackers.md", ["shaping-work", "delivering-work"]),
    "shared/scripts/work_items.py": ("scripts/work_items.py", ["shaping-work", "delivering-work"]),
}


def main():
    check = "--check" in sys.argv[1:]
    drift = 0
    for src_rel, (dst_rel, skills) in MAP.items():
        src = os.path.join(ROOT, src_rel)
        for skill in skills:
            dst = os.path.join(ROOT, GROUP, skill, dst_rel)
            same = os.path.exists(dst) and filecmp.cmp(src, dst, shallow=False)
            if same:
                continue
            drift += 1
            if check:
                print(f"drift: {GROUP}/{skill}/{dst_rel} differs from {src_rel}")
            else:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)
                print(f"copied {src_rel} -> {GROUP}/{skill}/{dst_rel}")
    if check and drift:
        print(f"{drift} file(s) out of date; run scripts/sync_shared.py")
        sys.exit(1)
    print("shared files are in sync" if not drift or not check else "")


if __name__ == "__main__":
    main()
