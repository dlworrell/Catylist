"""The inventory validator accepts the real inventory and refuses broken ones."""

import copy
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_repository as vr  # noqa: E402

INVENTORY = json.loads((ROOT / vr.INVENTORY_PATH).read_text(encoding="utf-8"))


class InventoryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shutil.copytree(ROOT / "docs", self.root / "docs")
        (self.root / "inventory").mkdir()
        self.document = copy.deepcopy(INVENTORY)
        self.entries = {e["full_name"].split("/")[1]: e for e in self.document["repositories"]}
        self.state = self.entries["code-noodling"]["desired_state"]

    def errors(self):
        (self.root / vr.INVENTORY_PATH).write_text(json.dumps(self.document), encoding="utf-8")
        with mock.patch.object(vr, "ROOT", self.root):
            return vr.validate_inventory()

    def refused(self, expected):
        errors = self.errors()
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(expected, errors[0])

    def test_real_inventory_is_valid(self):
        self.assertEqual(self.errors(), [])

    def test_revision(self):
        for value in (None, 0, -1, True, "1", 1.0):
            with self.subTest(value=value):
                self.document["revision"] = value
                self.refused("revision must be")

    def test_protected_repository_needs_a_desired_state(self):
        del self.entries["AES"]["desired_state"]
        self.refused("dlworrell/AES: desired_state must be an object")

    def test_excluded_repository_may_not_have_one(self):
        self.entries["cglm"]["desired_state"] = self.state
        self.refused("dlworrell/cglm: only a protected repository")

    def test_baseline(self):
        for field, value, expected in (
            ("authority", "docs/missing.md", "authority"),
            ("ruleset_profiles", ["protect-everything"], "ruleset_profiles"),
            ("ruleset_profiles", [[]], "ruleset_profiles"),
            ("integration_ruleset_profile", None, "integration_ruleset_profile"),
            ("integration_checks", {"main": []}, "integration_checks"),
            ("standards", ["DEV-001"], "standards must list"),
            ("standards", ["AES-002", "AES-002"], "duplicate"),
        ):
            with self.subTest(field=field, value=value):
                self.document["baseline"] = {**INVENTORY["baseline"], field: value}
                self.refused(expected)
        self.document["baseline"] = None
        self.refused("baseline must be an object")

    def test_required_checks(self):
        good = self.state["required_checks"]
        for value in ({**good, "main": ["a", "a"]}, {**good, "main": [""]}, {**good, "other": []},
                      {"main": []}, {**good, "main": "validate"}, {**good, "main": [[]]}, []):
            with self.subTest(value=value):
                self.state["required_checks"] = value
                self.refused("required_checks must list")

    def test_unknown_values_need_a_reason(self):
        self.state["required_checks"] = None
        self.refused("exactly the fields that are null")
        self.state["unresolved"] = {"required_checks": " "}
        self.assertTrue(any("must give a reason" in e for e in self.errors()))
        self.state["unresolved"] = {"required_checks": "Not confirmed yet."}
        self.assertEqual(self.errors(), [])

    def test_a_known_value_may_not_be_called_unresolved(self):
        self.state["unresolved"] = {"scopes": "Not read."}
        self.refused("exactly the fields that are null")

    def test_standards(self):
        good = self.state["standards"][0]
        for value, expected in (
            ([], "AES-SEC-002 needs an entry"),
            ([good, good], "listed twice"),
            ([{**good, "applicability": "maybe"}], "unknown applicability"),
            ([{**good, "applicability": []}], "unknown applicability"),
            ([{**good, "applicability": "not-applicable", "reason": ""}], "not-applicable needs a reason"),
            ([{"id": good["id"], "applicability": "undecided"}], "undecided needs a reason"),
            ([good, {"id": "SEC", "applicability": "applicable"}], "AES identifier"),
        ):
            with self.subTest(value=value):
                self.state["standards"] = value
                self.refused(expected)

    def test_scopes(self):
        good = {"id": "one", "path": "one/"}
        for value, expected in (
            ([good, {"id": "one", "path": "two/"}], "share the same id"),
            ([good, {"id": "two", "path": "one/"}], "share the same path"),
            ([{"id": "one", "path": "one"}], "invalid path"),
            ([{"id": "one", "path": "a/b/"}], "invalid path"),
            ([{"id": "one", "path": "../"}], "invalid path"),
            ([{"path": "one/"}], "invalid id"),
            ("one", "scopes must be an array"),
        ):
            with self.subTest(value=value):
                self.state["scopes"] = value
                self.refused(expected)

    def test_other_fields(self):
        self.state["integration_branches"] = "yes"
        self.refused("integration_branches must be")
        self.state["integration_branches"] = True
        self.state["scope"] = []
        self.refused("unknown field scope")


if __name__ == "__main__":
    unittest.main()
