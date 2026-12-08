"""Refusal paths of the release workflow's verify job (scripts/release_gate.py).

Every decision the Release workflow makes before publishing is taken by the script, so these
tests pin them: main only, plain versions, the tag lookup's three outcomes, and which check runs
and commit statuses count. Run with ``python3 -m unittest discover -s tests``.
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import release_gate as gate  # noqa: E402

SCRIPT = ROOT / "scripts" / "release_gate.py"
RUN = "4242"
EARLIER = "3131"
OWN = f"https://github.com/dlworrell/Catylist/actions/runs/{RUN}/job/1"
EARLIER_URL = f"https://github.com/dlworrell/Catylist/actions/runs/{EARLIER}/job/7"
OTHER = "https://github.com/dlworrell/Catylist/actions/runs/1717/job/9"


def run(name, status="completed", conclusion="success", url=OTHER):
    return {"name": name, "status": status, "conclusion": conclusion, "details_url": url}


def cli(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False)


class RefAndVersionTests(unittest.TestCase):
    def test_only_main_is_released(self):
        self.assertIsNone(gate.ref_problem("refs/heads/main"))
        for ref in ("refs/heads/dev-daily", "refs/heads/fitment", "refs/tags/v1.0.0", ""):
            with self.subTest(ref=ref):
                self.assertIsNotNone(gate.ref_problem(ref))

    def test_plain_versions_pass(self):
        for version in ("0.1.0", "10.20.30", "0.1.0-rc.1", "1.0.0-beta.2.x"):
            with self.subTest(version=version):
                self.assertIsNone(gate.version_problem(version))

    def test_other_versions_are_refused(self):
        for version in ("v0.1.0", "0.1", "0.1.0.0", "0.1.0-", "0.1.0+build", "0.1.0-rc 1", "0.1.0\n", "",
                        "1.0.0-rc.1;rm"):
            with self.subTest(version=version):
                self.assertIsNotNone(gate.version_problem(version))


class TagLookupTests(unittest.TestCase):
    """git ls-remote --exit-code: 0 found, 2 absent, anything else a failed lookup (#53, #92)."""

    def test_absent_tag_proceeds(self):
        self.assertIsNone(gate.tag_problem(2, "1.0.0"))

    def test_existing_tag_refuses(self):
        self.assertIn("already exists", gate.tag_problem(0, "1.0.0") or "")

    def test_a_failed_lookup_refuses_instead_of_reading_as_absent(self):
        for status in (1, 128, 255):
            with self.subTest(status=status):
                self.assertIn("ls-remote failed", gate.tag_problem(status, "1.0.0") or "")

    def test_cli_exit_codes(self):
        self.assertEqual(cli("tag-lookup", "2", "1.0.0").returncode, 0)
        for status in ("0", "128"):
            result = cli("tag-lookup", status, "1.0.0")
            self.assertEqual(result.returncode, 1, status)
            self.assertTrue(result.stdout.startswith("::error::"), result.stdout)


class CheckTests(unittest.TestCase):
    def test_all_green_passes(self):
        runs = [run("build"), run("lint", conclusion="skipped"), run("docs", conclusion="neutral")]
        self.assertEqual(gate.check_problems(runs, [], RUN), [])

    def test_a_pending_or_failing_check_run_refuses(self):
        for bad in (run("slow", status="in_progress", conclusion=None), run("queued", status="queued", conclusion=None),
                    run("build", conclusion="failure"), run("build", conclusion="cancelled"),
                    run("build", conclusion="timed_out"), run("build", conclusion="action_required")):
            with self.subTest(bad=bad):
                problems = gate.check_problems([run("ok"), bad], [], RUN)
                self.assertEqual(len(problems), 1)
                self.assertIn(bad["name"], problems[0])

    def test_commit_statuses_must_succeed(self):
        self.assertEqual(gate.check_problems([run("build")], [{"context": "ci/ext", "state": "success"}], RUN), [])
        for state in ("pending", "failure", "error"):
            with self.subTest(state=state):
                problems = gate.check_problems([run("build")], [{"context": "ci/ext", "state": state}], RUN)
                self.assertEqual(problems, [f"ci/ext: status {state}"])

    def test_nothing_to_go_on_refuses(self):
        self.assertTrue(gate.check_problems([], [], RUN))

    def test_this_runs_own_jobs_are_excluded_by_run_id_whatever_they_are_called(self):
        own = [run("Verify main", status="in_progress", conclusion=None, url=OWN),
               run("A renamed publish job", status="queued", conclusion=None, url=OWN)]
        self.assertEqual(gate.check_problems([run("build"), *own], [], RUN), [])
        # The same name in a run that is not a Release run still counts.
        other = run("Verify main", status="in_progress", conclusion=None)
        self.assertNotEqual(gate.check_problems([run("build"), other], [], RUN), [])

    def test_earlier_release_runs_on_the_commit_do_not_refuse(self):
        earlier = [run("Verify main", conclusion="failure", url=EARLIER_URL),
                   run("Publish (parks for owner approval)", conclusion="failure", url=EARLIER_URL)]
        self.assertEqual(gate.check_problems([run("build"), *earlier], [], RUN, [EARLIER]), [])
        # Without the earlier run's id they would count, which was the defect (#91).
        self.assertNotEqual(gate.check_problems([run("build"), *earlier], [], RUN), [])

    def test_a_failed_unrelated_workflow_still_refuses(self):
        problems = gate.check_problems([run("build", conclusion="failure")], [], RUN, [EARLIER])
        self.assertEqual(problems, ["build: completed failure"])

    def test_run_ids_must_be_digits(self):
        with self.assertRaises(ValueError):
            gate.check_problems([run("build")], [], RUN, ["12; rm -rf /"])
        with self.assertRaises(ValueError):
            gate.check_problems([run("build")], [], "abc")


class ChecksCliTests(unittest.TestCase):
    def setUp(self):
        self._dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._dir.cleanup)
        self.tmp = Path(self._dir.name)

    def write(self, name, lines):
        path = self.tmp / name
        path.write_text("".join(line + "\n" for line in lines), encoding="utf-8")
        return path

    def test_earlier_release_runs_file_is_honoured(self):
        runs = self.write("runs.jsonl", [json.dumps(run("build")),
                                         json.dumps(run("Verify main", conclusion="failure", url=EARLIER_URL))])
        statuses = self.write("statuses.jsonl", [])
        release_runs = self.write("release-runs.txt", [EARLIER, RUN])
        refused = cli("checks", "--check-runs", str(runs), "--statuses", str(statuses), "--run-id", RUN)
        self.assertEqual(refused.returncode, 1)
        self.assertIn("Verify main", refused.stdout)
        passed = cli("checks", "--check-runs", str(runs), "--statuses", str(statuses), "--run-id", RUN,
                     "--release-runs", str(release_runs))
        self.assertEqual(passed.returncode, 0, passed.stdout + passed.stderr)

    def test_no_runs_and_no_statuses_refuses(self):
        empty = self.write("empty.jsonl", [])
        result = cli("checks", "--check-runs", str(empty), "--statuses", str(empty), "--run-id", RUN)
        self.assertEqual(result.returncode, 1)
        self.assertIn("No check has run", result.stdout)

    def test_unreadable_input_refuses(self):
        bad = self.write("bad.jsonl", ["not json"])
        empty = self.write("empty.jsonl", [])
        result = cli("checks", "--check-runs", str(bad), "--statuses", str(empty), "--run-id", RUN)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Cannot evaluate", result.stdout)


if __name__ == "__main__":
    unittest.main()
