"""Tests for shared/scripts. Run from the repository root:  python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINT = os.path.join(ROOT, "shared", "scripts", "docs_lint.py")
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

    def lint(self):
        code, out = run(LINT, self.root, "--json")
        return code, json.loads(out)

    def codes(self, level="error"):
        return sorted({i["code"] for i in self.lint()[1]["items"] if i["level"] == level})


class LintTests(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.addCleanup(self.r.tmp.cleanup)

    def test_clean_repo_passes(self):
        code, rep = self.r.lint()
        self.assertEqual((code, rep["errors"], rep["warnings"]), (0, 0, 0), rep["items"])

    def test_missing_frontmatter(self):
        self.r.write("docs/notes.md", "# no frontmatter\n")
        self.assertEqual(self.r.codes(), ["frontmatter"])

    def test_bad_status_and_type(self):
        self.r.write("docs/x.md", FM.format(type="memo", status="Accepted", extra=""))
        self.assertEqual(self.r.codes(), ["status", "type"])

    def test_unregistered_prefix_and_width(self):
        self.r.write("docs/x.md", FM.format(type="research", status="draft", extra="") + "See R-01 and REQ-1 and O-12.\n")
        self.assertEqual(self.r.codes(), ["id-prefix", "id-width"])

    def test_standards_and_code_are_not_ids(self):
        self.r.write("docs/x.md", FM.format(type="research", status="draft", extra="") +
                     "UTF-8, SHA-256, ISO-8601, `X-01` and https://example.com/R-01\n\n```\nR-99\n```\n")
        self.assertEqual(self.r.codes(), [])

    def test_decision_defined_outside_register(self):
        self.r.write("docs/features/FEAT-001-mail/design.md",
                     FM.format(type="design", status="draft", extra="feature: FEAT-001\n") + "| D-002 | Use a queue |\n")
        self.assertEqual(self.r.codes(), ["id-home"])

    def test_duplicate_definition(self):
        self.r.write("docs/decisions.md", FM.format(type="decisions", status="active", extra="") +
                     "| D-001 | a |\n| D-001 | b |\n")
        self.assertEqual(self.r.codes(), ["id-duplicate"])

    def test_long_form_decision_needs_a_row(self):
        self.r.write("docs/decisions/D-007-queue.md", FM.format(type="decision", status="draft", extra="") + "# D-007 — Queue\n")
        self.assertEqual(self.r.codes(), ["decision-register"])

    def test_feature_folder_and_key(self):
        self.r.write("docs/features/008-thing/brief.md", FM.format(type="brief", status="draft", extra=""))
        self.assertEqual(self.r.codes(), ["feature-folder"])
        self.r.write("docs/features/FEAT-001-mail/design.md", FM.format(type="design", status="draft", extra="feature: FEAT-002\n"))
        self.assertIn("feature", self.r.codes())

    def test_revision_history_and_override(self):
        self.r.write("docs/x.md", FM.format(type="research", status="draft", extra="") + "## 9. Revision History\n")
        self.assertEqual(self.r.codes(), ["revision-history"])
        self.r.write(".docs-conventions.json", json.dumps({"allow_revision_history": True, "extra_prefixes": ["ADR"]}))
        self.r.write("docs/y.md", FM.format(type="research", status="draft", extra="") + "| ADR-001 | old style |\n")
        self.assertEqual(self.r.codes(), [])

    def test_an_adopted_repository_keeps_its_identifier_widths(self):
        self.r.write("docs/product/prd.md", FM.format(type="product", status="draft", extra="") +
                     "| R-04 | Import from the source |\n| G-01 | Find an owner in a minute |\n\nSee R-04, G-01.\n")
        self.assertEqual(self.r.codes(), ["id-prefix", "id-width"])
        self.r.write(".docs-conventions.json", json.dumps({"extra_prefixes": ["R"], "id_widths": {"R": 2, "G": 2}}))
        self.assertEqual(self.r.codes(), [])
        self.r.write("docs/x.md", FM.format(type="research", status="draft", extra="") + "See REQ-1 and G-001.\n")
        self.assertEqual(self.r.codes(), ["id-width"])

    def test_bad_id_widths_is_a_clean_error(self):
        self.r.write(".docs-conventions.json", json.dumps({"id_widths": {"R": "two"}}))
        code, out = run(LINT, self.r.root)
        self.assertEqual(code, 1)
        self.assertIn("id_widths", out)

    def test_archived_document_is_checked_for_frontmatter_only(self):
        body = "# Old design\n\n| D-01 | local choice |\n| WP-002 ← WP-001 | table |\n\nR-04, AC-3.\n\n## Lịch sử sửa đổi\n"
        self.r.write("docs/features/FEAT-002-sync/design.md",
                     FM.format(type="design", status="archived", extra="feature: FEAT-002\n") + body)
        self.assertEqual(self.r.codes(), [])
        self.r.write("docs/features/FEAT-002-sync/design.md",
                     FM.format(type="design", status="active", extra="feature: FEAT-002\n") + body)
        self.assertEqual(self.r.codes(), ["id-home", "id-prefix", "id-width", "revision-history"])
        self.r.write("docs/features/FEAT-002-sync/design.md", "# Old design without frontmatter\n")
        self.assertEqual(self.r.codes(), ["frontmatter"])

    def test_broken_override_file_is_a_clean_error(self):
        self.r.write(".docs-conventions.json", "{not json")
        code, out = run(LINT, self.r.root)
        self.assertNotEqual(code, 0)
        self.assertNotIn("Traceback", out)

    def test_agents_budget_and_state_warning(self):
        self.r.write("AGENTS.md", "# AGENTS.md\n\n## Current state\n\n" + "x" * 9000)
        self.assertEqual(self.r.codes(), ["agents-size"])
        self.assertEqual(self.r.codes("warning"), ["agents-state"])

    def test_unresolved_and_cross_feature_reference(self):
        self.r.write("docs/features/FEAT-002-other/brief.md",
                     FM.format(type="brief", status="draft", extra="feature: FEAT-002\n") +
                     "Builds on FEAT-001/REQ-001 and on REQ-009 and D-001 and D-044.\n")
        items = [i for i in self.r.lint()[1]["items"] if i["code"] == "id-unresolved"]
        self.assertEqual(sorted(i["message"].split()[0] for i in items), ["D-044", "REQ-009"])

    def test_product_questions_and_requirements_are_project_wide(self):
        self.r.write("docs/product/prd.md", FM.format(type="product", status="draft", extra="") +
                     "| REQ-020 | Mail survives a restart |\n| Q-001 | Which language? |\n")
        self.r.write("docs/decisions/D-001-language.md", FM.format(type="decision", status="draft", extra="") +
                     "# D-001 — Language\n\nDecides Q-001, driven by REQ-020. Not Q-002.\n")
        items = [i for i in self.r.lint()[1]["items"] if i["code"] == "id-unresolved"]
        self.assertEqual([i["message"].split()[0] for i in items], ["Q-002"])

    def test_inline_acceptance_criteria_are_definitions(self):
        self.r.write("docs/features/FEAT-001-mail/brief.md", BRIEF + "| REQ-004 | x | AC-001: defined twice |\n")
        self.assertEqual(self.r.codes(), ["id-duplicate"])

    def test_feature_number_may_not_shadow_a_product_number(self):
        self.r.write("docs/product/prd.md", FM.format(type="product", status="draft", extra="") +
                     "| REQ-001 | A product-wide requirement |\n")
        self.assertEqual(self.r.codes(), ["id-shadow"])

    def test_change_file_cites_without_defining(self):
        self.r.write("docs/features/FEAT-001-mail/changes/CHG-001-drop.md",
                     FM.format(type="change", status="draft", extra="feature: FEAT-001\n") +
                     "# CHG-001\n\n- REQ-002: dropped\n- AC-002: no longer applies\n- WP-002: removed\n- D-001: unchanged\n")
        code, rep = self.r.lint()
        self.assertEqual((rep["errors"], rep["warnings"]), (0, 0), rep["items"])

    def test_archived_long_form_decision_needs_no_row(self):
        self.r.write("docs/decisions/D-007-queue.md", FM.format(type="decision", status="archived", extra="") + "# Queue\n")
        self.assertEqual(self.r.codes(), [])

    def test_plan_status_marks_warn(self):
        self.r.write("docs/features/FEAT-001-mail/plan.md", PLAN + "\n- [x] WP-001 done\n")
        self.assertIn("plan-status", self.r.codes("warning"))


class WorkItemTests(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.addCleanup(self.r.tmp.cleanup)

    def test_check_passes(self):
        code, out = run(ITEMS, "check", self.r.plan)
        self.assertEqual(code, 0, out)
        self.assertIn("3 work packages, 0 errors", out)

    def test_id_width_follows_the_project(self):
        self.r.write(".docs-conventions.json", json.dumps({"id_width": 4}))
        code, out = run(ITEMS, "check", self.r.plan)
        self.assertEqual(code, 1)
        self.assertIn("use 4 digits", out)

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
                  .replace("- outcome: an old store opens after upgrade\n", "") + "\n### WP-9 — Bad width\n\n- outcome: x\n- acceptance: y\n- depends: WP-777\n- risk: none\n"
        self.r.write("docs/features/FEAT-001-mail/plan.md", bad)
        code, out = run(ITEMS, "check", self.r.plan)
        self.assertEqual(code, 1)
        for needle in ("dependency cycle", "unknown risk", "field 'outcome' is missing", "use 3 digits", "depends on WP-777"):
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
        # init again keeps status; the state file itself passes the lint
        run(ITEMS, "init", self.r.plan)
        self.assertIn("3/3 done", run(ITEMS, "status", self.r.plan)[1])
        rep = self.r.lint()[1]
        self.assertEqual((rep["errors"], rep["warnings"]), (0, 0), rep["items"])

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
        rep = self.r.lint()[1]
        self.assertEqual((rep["errors"], rep["warnings"]), (0, 0), rep["items"])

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
