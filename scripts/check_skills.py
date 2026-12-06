#!/usr/bin/env python3
"""Check the repository invariants that keep a release consistent.

  python3 scripts/check_skills.py

Checks:
  - every skill sits at skills/<bucket>/<skill>/ with a known bucket, and each
    bucket's README.md links every skill in it
  - every SKILL.md has a frontmatter block with a non-empty `name` and `description`,
    and `name` equals its folder name; names are unique across the repo
  - frontmatter parses as YAML (with PyYAML when installed, as the installers do;
    otherwise a stricter-than-needed stand-in that flags unquoted ": " in a value)
  - a skill in an unshipped bucket is hidden from the `skills` installer
    (`metadata:` / `  internal: true` in its frontmatter), and a shipped one is not
  - the promoted skills (every skill in a shipped bucket)
    are exactly the `skills` listed in .claude-plugin/plugin.json
  - README.md links every promoted skill's folder
  - CHANGELOG.md has a section for the version in .claude-plugin/plugin.json

Exits 1 on any failure. Standard library only; PyYAML is optional.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHIPPED_BUCKETS = ("engineering", "productivity", "tools")
UNSHIPPED_BUCKETS = ("in-progress", "deprecated")

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover - depends on the environment
    yaml = None


def skill_dirs():
    for base, dirs, files in os.walk(os.path.join(ROOT, "skills")):
        dirs.sort()
        if "SKILL.md" in files:
            yield os.path.relpath(base, ROOT).replace(os.sep, "/")


def parse_frontmatter(text):
    """Return (dict, error). Error is None when the block parses."""
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        return None, "no frontmatter block"
    block = match.group(1)
    if yaml is not None:
        try:
            data = yaml.safe_load(block)
        except yaml.YAMLError as exc:
            return None, str(exc).splitlines()[0]
        if not isinstance(data, dict):
            return None, "frontmatter is not a mapping"
        return data, None
    data = {}
    for line in block.splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None, f"cannot parse line: {line!r}"
        value = value.strip()
        quoted = len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'"
        if quoted:
            value = value[1:-1]
        elif ": " in value or value.endswith(":") or (value and value[0] in "&*!|>%@`[{"):
            return None, f"`{key}` needs quoting (contains ': ' or starts with a YAML indicator)"
        data[key.strip()] = value
    return data, None


def is_internal(text):
    """True when the frontmatter sets metadata.internal, which hides the skill from `npx skills`.

    Reads the block form only (`metadata:` then an indented `internal: true`), the form
    the installer documents; "true" and "1", quoted or not, count as set.
    """
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        return False
    meta = re.search(r"^metadata:[ \t]*\r?\n((?:[ \t]+.*(?:\r?\n|$))+)", match.group(1), re.M)
    if not meta:
        return False
    return re.search(r"^[ \t]+internal:[ \t]*[\"']?(true|1)[\"']?[ \t]*$", meta.group(1), re.M) is not None


def main():
    failures = []
    names = {}
    promoted = []
    by_bucket = {b: [] for b in SHIPPED_BUCKETS + UNSHIPPED_BUCKETS}

    for rel in skill_dirs():
        path = os.path.join(ROOT, rel, "SKILL.md")
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        data, error = parse_frontmatter(text)
        if error:
            failures.append(f"{rel}/SKILL.md: {error}")
            continue
        for key in ("name", "description"):
            if not isinstance(data.get(key), str) or not data[key].strip():
                failures.append(f"{rel}/SKILL.md: missing `{key}`")
        name = data.get("name")
        if isinstance(name, str) and name != os.path.basename(rel):
            failures.append(f"{rel}/SKILL.md: name `{name}` does not match folder `{os.path.basename(rel)}`")
        if name in names:
            failures.append(f"{rel}: skill name `{name}` also used by {names[name]}")
        names[name] = rel
        parts = rel.split("/")
        if len(parts) != 3 or parts[1] not in by_bucket:
            failures.append(f"{rel}: a skill must sit at skills/<bucket>/<skill>/, bucket one of {', '.join(by_bucket)}")
            continue
        by_bucket[parts[1]].append(parts[2])
        internal = is_internal(text)
        if parts[1] in SHIPPED_BUCKETS:
            promoted.append(rel)
            if internal:
                failures.append(f"{rel}/SKILL.md: shipped skill sets metadata.internal, so `npx skills` hides it")
        elif not internal:
            failures.append(f"{rel}/SKILL.md: skill in {parts[1]}/ must set `metadata:` / `  internal: true` so `npx skills` hides it")

    for bucket, skills in by_bucket.items():
        readme_path = os.path.join(ROOT, "skills", bucket, "README.md")
        if not os.path.exists(readme_path):
            failures.append(f"skills/{bucket}/README.md: missing")
            continue
        with open(readme_path, encoding="utf-8") as fh:
            bucket_readme = fh.read()
        for skill in skills:
            if f"(./{skill}/SKILL.md)" not in bucket_readme:
                failures.append(f"skills/{bucket}/README.md: no link `(./{skill}/SKILL.md)` to {skill}")

    with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as fh:
        plugin = json.load(fh)
    listed = [p[2:] if p.startswith("./") else p for p in plugin.get("skills", [])]
    for rel in sorted(set(promoted) - set(listed)):
        failures.append(f"plugin.json: promoted skill {rel} is not listed in `skills`")
    for rel in sorted(set(listed) - set(promoted)):
        failures.append(f"plugin.json: `skills` lists {rel}, which is not a promoted skill")

    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
        readme = fh.read()
    for rel in promoted:
        if f"({rel}/)" not in readme and f"({rel}/SKILL.md)" not in readme:
            failures.append(f"README.md: no link to promoted skill {rel}/")

    version = plugin.get("version", "")
    with open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8") as fh:
        changelog = fh.read()
    if not re.search(rf"^## {re.escape(version)}\b", changelog, re.M):
        failures.append(f"CHANGELOG.md: no `## {version}` section for the plugin.json version")

    if failures:
        print("\n".join(failures))
        print(f"\n{len(failures)} problem(s).")
        sys.exit(1)
    parser = "PyYAML" if yaml is not None else "stand-in parser"
    print(f"{len(names)} skills checked ({len(promoted)} promoted, frontmatter via {parser}); all invariants hold.")


if __name__ == "__main__":
    main()
