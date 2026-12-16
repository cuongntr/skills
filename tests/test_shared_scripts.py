"""Tests for shared/scripts. Run from the repository root:  python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ITEMS = os.path.join(ROOT, "shared", "scripts", "work_items.py")

FM = "---\ntype: {type}\nstatus: {status}\nowner: someone\nsummary: A test document.\n{extra}---\n\n"
PLAN = FM.format(type="plan", status="active", extra="feature: FEAT-001\n") + """# Plan

## Work packages

### WP-001 — Store mail

- outcome: a sent mail is stored
- acceptance: AC-001
- reads: design.md#store
- depends: none
- risk: none

### WP-002 — Deliver mail

- outcome: a stored mail reaches its recipient
- acceptance: AC-002
- depends: WP-001
- risk: contract

### WP-003 — Migrate the store

- outcome: an old store opens after upgrade
- acceptance: AC-003
- depends: WP-001, WP-002
- risk: schema, data
"""
BRIEF = FM.format(type="brief", status="active", extra="feature: FEAT-001\n") + """# FEAT-001

| ID | Requirement | Acceptance |
|---|---|---|
| REQ-001 | Mail is stored | AC-001: a sent mail is listed after restart |
| REQ-002 | Mail is delivered | AC-002: the recipient sees it |
| REQ-003 | Old stores open | AC-003: a v1 store opens |
"""


def run(script, *args, cwd=None):
    p = subprocess.run([sys.executable, script, *args], capture_output=True, text=True, cwd=cwd)
    return p.returncode, p.stdout + p.stderr


class Repo:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.write("AGENTS.md", "# AGENTS.md\n")
        self.write("docs/decisions.md", FM.format(type="decisions", status="active", extra="") +
                   "| ID | Decision |\n|---|---|\n| D-001 | Use SQLite |\n")
        self.write("docs/features/FEAT-001-mail/brief.md", BRIEF)
        self.write("docs/features/FEAT-001-mail/plan.md", PLAN)
        self.plan = os.path.join(self.root, "docs/features/FEAT-001-mail/plan.md")

    def write(self, rel, text):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)


class WorkItemTests(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.addCleanup(self.r.tmp.cleanup)

    def test_check_passes(self):
        code, out = run(ITEMS, "check", self.r.plan)
        self.assertEqual(code, 0, out)
        self.assertIn("3 work packages, 0 errors", out)

    def test_a_plan_keeps_the_numbers_it_has(self):
        # an existing repository's packages are not renumbered to fit: WP-01 is as good as WP-001
        self.r.write("docs/features/FEAT-001-mail/plan.md", PLAN.replace("WP-00", "WP-0"))
        code, out = run(ITEMS, "check", self.r.plan)
        self.assertEqual(code, 0, out)
        self.assertIn("3 work packages, 0 errors", out)
        run(ITEMS, "init", self.r.plan)
        self.assertIn("WP-01", run(ITEMS, "ready", self.r.plan)[1])

    def test_ready_needs_a_source_of_status(self):
        code, out = run(ITEMS, "ready", self.r.plan)
        self.assertEqual(code, 2)
        self.assertIn("--status-json", out)

    def test_source_is_relative_to_the_repository(self):
        with tempfile.TemporaryDirectory() as elsewhere:
            out = run(ITEMS, "export", self.r.plan, "--json", cwd=elsewhere)[1]
        self.assertIn("Source: docs/features/FEAT-001-mail/plan.md § WP-001", json.loads(out)[0]["body"])

    def test_check_reports_each_problem(self):
        bad = PLAN.replace("- depends: none\n", "- depends: WP-003\n").replace("- risk: contract", "- risk: scary") \
                  .replace("- outcome: an old store opens after upgrade\n", "") + "\n### WP-004 — Depends on nothing known\n\n- outcome: x\n- acceptance: y\n- depends: WP-777\n- risk: none\n"
        self.r.write("docs/features/FEAT-001-mail/plan.md", bad)
        code, out = run(ITEMS, "check", self.r.plan)
        self.assertEqual(code, 1)
        for needle in ("dependency cycle", "unknown risk", "field 'outcome' is missing", "depends on WP-777"):
            self.assertIn(needle, out)

    def test_export_is_a_pointer_with_tiers(self):
        code, out = run(ITEMS, "export", self.r.plan, "--json", cwd=self.r.root)
        items = json.loads(out)
        self.assertEqual([i["key"] for i in items], ["FEAT-001/WP-001", "FEAT-001/WP-002", "FEAT-001/WP-003"])
        self.assertEqual(items[0]["verification"], "scoped")
        self.assertEqual((items[1]["verification"], items[1]["independent_check"]), ("full", "required"))
        self.assertEqual(items[2]["depends"], ["FEAT-001/WP-001", "FEAT-001/WP-002"])
        self.assertIn("risk:schema", items[2]["labels"])
        self.assertIn("docs/features/FEAT-001-mail/plan.md § WP-001", items[0]["body"])

    def test_markdown_tracker_flow(self):
        self.assertEqual(run(ITEMS, "init", self.r.plan)[0], 0)
        self.assertIn("FEAT-001/WP-001", run(ITEMS, "ready", self.r.plan)[1])
        self.assertNotIn("WP-002", run(ITEMS, "ready", self.r.plan)[1])
        code, out = run(ITEMS, "set", self.r.plan, "WP-002", "doing")
        self.assertNotEqual(code, 0)
        self.assertIn("depends on WP-001", out)
        code, out = run(ITEMS, "set", self.r.plan, "WP-001", "done")
        self.assertNotEqual(code, 0)
        self.assertIn("needs --evidence", out)
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-001", "done", "--evidence", "commit abc | tests pass")[0], 0)
        self.assertIn("FEAT-001/WP-002", run(ITEMS, "ready", self.r.plan)[1])
        self.assertIn("1/3 done", run(ITEMS, "status", self.r.plan)[1])
        # evidence written in the template's format, with acceptance ids, is still only a citation
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-002", "blocked", "--evidence", "needs an answer")[0], 0)
        self.assertNotEqual(run(ITEMS, "set", self.r.plan, "WP-002", "done")[0], 0)   # a blocking note is not evidence
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-002", "done", "--evidence",
                             "commit def; full: make test pass; AC-002 — pass — delivery test")[0], 0)
        # a package dropped by an approved change leaves the plan and can only be closed
        self.r.write("docs/features/FEAT-001-mail/plan.md", PLAN.split("### WP-003")[0])
        self.assertNotEqual(run(ITEMS, "set", self.r.plan, "WP-003", "doing")[0], 0)
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-003", "done", "--evidence", "dropped by CHG-001")[0], 0)
        self.assertIn("no longer in the plan", run(ITEMS, "status", self.r.plan)[1])
        self.r.write("docs/features/FEAT-001-mail/plan.md", PLAN)
        self.r.write("docs/features/FEAT-001-mail/changes/CHG-001-drop.md",
                     FM.format(type="change", status="active", extra="feature: FEAT-001\n") + "# CHG-001\n")
        # init again keeps status
        run(ITEMS, "init", self.r.plan)
        self.assertIn("3/3 done", run(ITEMS, "status", self.r.plan)[1])

    def test_an_item_in_progress_cannot_be_taken_again(self):
        run(ITEMS, "init", self.r.plan)
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-001", "doing")[0], 0)
        self.assertIn("nothing ready", run(ITEMS, "ready", self.r.plan)[1])
        code, out = run(ITEMS, "set", self.r.plan, "WP-001", "doing")
        self.assertNotEqual(code, 0)
        self.assertIn("already doing", out)
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-001", "review")[0], 0)

    def test_log_keeps_blocks_and_counts_rounds(self):
        run(ITEMS, "init", self.r.plan)
        run(ITEMS, "set", self.r.plan, "WP-001", "doing")
        back = "ITEM: FEAT-001/WP-001\nCHECK: SEND BACK\nROUND: 1\nFINDINGS:\n  1. a — b — c — d — AC-001\n"
        self.r.write("back.txt", back)
        code, out = run(ITEMS, "log", self.r.plan, "WP-001", "--file", os.path.join(self.r.root, "back.txt"))
        self.assertNotEqual(code, 0)
        self.assertIn("CAUSE", out)                       # a send-back needs a cause
        self.r.write("back.txt", back + "CAUSE: code-error\n")
        code, out = run(ITEMS, "log", self.r.plan, "WP-001", "--file", os.path.join(self.r.root, "back.txt"))
        self.assertEqual(code, 0, out)
        self.assertNotIn("Stop fixing", out)
        code, out = run(ITEMS, "log", self.r.plan, "WP-001", "--file", os.path.join(self.r.root, "back.txt"))
        self.assertIn("Stop fixing", out)                 # the second send-back: one last round
        code, out = run(ITEMS, "log", self.r.plan, "WP-001", "--file", os.path.join(self.r.root, "back.txt"))
        self.assertIn("take every open finding to the owner", out)   # the third: the owner decides
        self.r.write("other.txt", "ITEM: FEAT-001/WP-002\nRESULT: ready for check\n")
        self.assertNotEqual(run(ITEMS, "log", self.r.plan, "WP-001", "--file",
                                os.path.join(self.r.root, "other.txt"))[0], 0)
        log = os.path.join(os.path.dirname(self.r.plan), "work-items-log.md")
        self.assertEqual(open(log, encoding="utf-8").read().count("CHECK: SEND BACK"), 3)
        self.assertNotIn("SEND BACK", open(os.path.join(os.path.dirname(self.r.plan), "work-items.md"),
                                           encoding="utf-8").read())   # the table stays a table
        # the row is a one-line summary; set and init leave the log alone
        self.assertNotEqual(run(ITEMS, "set", self.r.plan, "WP-001", "done", "--evidence", "x" * 301)[0], 0)
        self.assertEqual(run(ITEMS, "set", self.r.plan, "WP-001", "done", "--evidence", "commit abc; PASS")[0], 0)
        run(ITEMS, "init", self.r.plan)
        out = run(ITEMS, "status", self.r.plan)[1]
        self.assertIn("sent back: WP-001 3", out)
        self.assertIn("causes: code-error 3", out)
        self.assertIn("1/3 done", out)

    def test_ready_from_an_external_tracker(self):
        self.r.write("st.json", json.dumps({"FEAT-001/WP-001": "done", "WP-002": "done"}))
        out = run(ITEMS, "ready", self.r.plan, "--status-json", os.path.join(self.r.root, "st.json"))[1]
        self.assertIn("FEAT-001/WP-003", out)
        code, out = run(ITEMS, "ready", self.r.plan, "--status-json", os.path.join(self.r.root, "missing.json"))
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", out)


class SyncTests(unittest.TestCase):
    def test_copies_match_shared(self):
        code, out = run(os.path.join(ROOT, "scripts", "sync_shared.py"), "--check")
        self.assertEqual(code, 0, out)


class RepoInvariantTests(unittest.TestCase):
    def test_repository_passes(self):
        code, out = run(os.path.join(ROOT, "scripts", "check_skills.py"))
        self.assertEqual(code, 0, out)

    def test_frontmatter_stand_in_parser(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        try:
            import check_skills
        finally:
            sys.path.pop(0)
        parse = check_skills.parse_frontmatter
        data, err = parse("---\nname: a\ndescription: \"Use when: x\"\n---\nbody\n")
        self.assertIsNone(err)
        self.assertEqual(data["description"], "Use when: x")
        self.assertIsNotNone(parse("---\nname: a\ndescription: Use when: x\n---\n")[1])
        self.assertEqual(parse("no frontmatter\n")[1], "no frontmatter block")
        data, err = parse("---\nname: a\ndescription: b\nmetadata:\n  internal: true\n---\n")
        self.assertIsNone(err)

    def test_internal_flag(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        try:
            import check_skills
        finally:
            sys.path.pop(0)
        internal = check_skills.is_internal
        head = "---\nname: a\ndescription: b\n"
        self.assertTrue(internal(head + "metadata:\n  internal: true\n---\n"))
        self.assertTrue(internal(head + "metadata:\n  owner: x\n  internal: \"1\"\n---\n"))
        self.assertFalse(internal(head + "metadata:\n  internal: false\n---\n"))
        self.assertFalse(internal(head + "---\ninternal: true\n"))
        self.assertFalse(internal(head + "internal: true\n---\n"))


if __name__ == "__main__":
    unittest.main()
