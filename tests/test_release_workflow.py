"""Exercise the shipped release-verification steps with offline fixtures."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "release.yml"
TAG = "Refuse an existing tag"
CHECKS = "Require every check on main's head to have passed"
SHA = "a" * 40

GIT_STUB = """#!/usr/bin/env bash
set -euo pipefail
case "$*" in
  'rev-parse HEAD') printf '%s\\n' "$FIXTURE_SHA" ;;
  'ls-remote --exit-code --tags origin refs/tags/v1.2.3') exit "$TAG_RESULT" ;;
  *) printf 'Unexpected git call: %s\\n' "$*" >&2; exit 70 ;;
esac
"""

GH_STUB = """#!/usr/bin/env bash
set -euo pipefail
[[ "$1" == api ]] || exit 70
shift
[[ "$1" != --paginate ]] || shift
path=$1
[[ $# == 3 && "$2" == --jq ]] || exit 70
case "$path" in
  "repos/$REPO/actions/runs/$RUN_ID") fixture=workflow ;;
  "repos/$REPO/actions/workflows/86/runs?head_sha=$FIXTURE_SHA&per_page=100") fixture=previous ;;
  "repos/$REPO/commits/$FIXTURE_SHA/check-runs?per_page=100") fixture=checks ;;
  "repos/$REPO/commits/$FIXTURE_SHA/status?per_page=100") fixture=statuses ;;
  *) printf 'Unexpected GitHub API path: %s\\n' "$path" >&2; exit 70 ;;
esac
if [[ "$fixture" == "$FAIL_API" ]]; then
  echo 'Simulated API read failure' >&2
  exit 1
fi
exec "$JQ_EXE" -r "$3" "$FIXTURE_DIR/$fixture.json"
"""


def step_script(name):
    """Read a named verify step's literal run block, not a copy of its code."""
    source = WORKFLOW.read_text(encoding="utf-8")
    verify = re.search(r"(?ms)^  verify:\n(.*?)(?=^  \w+:|\Z)", source)
    if not verify:
        raise AssertionError("Could not find the release workflow's verify job")
    heading = re.escape(f"      - name: {name}")
    matches = re.findall(rf"(?m)^{heading}\n((?:^ {{8,}}[^\n]*\n|^\n)*)", verify[1])
    if len(matches) != 1:
        raise AssertionError(f"Expected exactly one verify step named {name!r}")
    script = re.search(r"(?m)^        run: \|\n((?:^ {10,}[^\n]*\n|^\n)+)", matches[0])
    if not script:
        raise AssertionError(f"Expected a literal run block for {name!r}")
    return textwrap.dedent(script[1])


def check(name, *, run_id=None, status="completed", conclusion="success"):
    url = None if run_id is None else f"https://github.com/test/project/actions/runs/{run_id}/job/100"
    return {"name": name, "details_url": url, "status": status, "conclusion": conclusion}


class ReleaseWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.bash = shutil.which("bash")
        self.jq = shutil.which("jq")
        if not self.bash or not self.jq:
            self.fail("These tests need Bash and jq on PATH")
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name)
        self.summary = self.scratch / "summary"
        for name, program in (("git", GIT_STUB), ("gh", GH_STUB)):
            path = self.scratch / name
            path.write_text(program, encoding="utf-8")
            path.chmod(0o700)

    def run_step(self, name, *, tag=2, checks=(), statuses=(), fail_api=""):
        for key, fixture in {
            "workflow": {"workflow_id": 86},
            # Current run 111 isn't listed yet. Previous run 123 is listed.
            "previous": {"workflow_runs": [{"id": 123}]},
            "checks": {"check_runs": checks},
            "statuses": {"statuses": [{"context": "integration", "state": s} for s in statuses]},
        }.items():
            (self.scratch / f"{key}.json").write_text(json.dumps(fixture), encoding="utf-8")
        self.summary.write_text("", encoding="utf-8")
        env = {
            "PATH": os.pathsep.join((str(self.scratch), str(Path(self.bash).parent), os.defpath)),
            "HOME": str(self.scratch),
            "FIXTURE_DIR": str(self.scratch),
            "FIXTURE_SHA": SHA,
            "GITHUB_STEP_SUMMARY": str(self.summary),
            "JQ_EXE": self.jq,
            "REPO": "test/project",
            "RUN_ID": "111",
            "VERSION": "1.2.3",
            "TAG_RESULT": str(tag),
            "FAIL_API": fail_api,
        }
        return subprocess.run(
            [self.bash, "--noprofile", "--norc", "-eo", "pipefail", "-c", step_script(name)],
            cwd=self.scratch, env=env, capture_output=True, text=True, timeout=10, check=False,
        )

    def test_absent_tag_proceeds(self):
        result = self.run_step(TAG, tag=2)
        self.assertEqual(result.returncode, 0, result)
        self.assertIn("does not exist yet", result.stdout)

    def test_existing_tag_refuses(self):
        result = self.run_step(TAG, tag=0)
        self.assertEqual(result.returncode, 1, result)
        self.assertIn("already exists", result.stdout)

    def test_tag_lookup_failure_refuses(self):
        result = self.run_step(TAG, tag=128)
        self.assertEqual(result.returncode, 1, result)
        self.assertIn("cannot tell whether", result.stdout)

    def test_excludes_only_this_release_workflows_runs(self):
        result = self.run_step(CHECKS, checks=[
            check("previous release", run_id=123, conclusion="failure"),
            check("current release", run_id=111, status="in_progress", conclusion=None),
            check("unrelated CI", run_id=12),
            check("external CI without a URL"),
        ], statuses=["success"])
        self.assertEqual(result.returncode, 0, result)
        self.assertIn("All 3 checks and statuses", self.summary.read_text(encoding="utf-8"))

    def test_does_not_hide_failing_checks_from_other_integrations(self):
        for altered in (
            check("other Actions run", run_id=12, conclusion="failure"),
            check("unlinked check", conclusion="failure"),
            check("external URL", conclusion="failure") | {"details_url": "https://ci.example/job/7"},
        ):
            with self.subTest(name=altered["name"]):
                result = self.run_step(CHECKS, checks=[altered])
                self.assertEqual(result.returncode, 1, result)
                self.assertIn(altered["name"], result.stdout)

    def test_pending_or_failing_legacy_status_refuses(self):
        for state in ("pending", "failure", "error"):
            with self.subTest(state=state):
                result = self.run_step(CHECKS, checks=[check("green CI")], statuses=[state])
                self.assertEqual(result.returncode, 1, result)
                self.assertIn(f"integration\tstatus\t{state}", result.stdout)

    def test_no_independent_evidence_refuses(self):
        result = self.run_step(CHECKS, checks=[check("release itself", run_id=111)])
        self.assertEqual(result.returncode, 1, result)
        self.assertIn("nothing proves it is releasable", result.stdout)

    def test_status_api_failure_refuses_even_if_check_runs_pass(self):
        result = self.run_step(CHECKS, checks=[check("green CI")], fail_api="statuses")
        self.assertEqual(result.returncode, 1, result)
        self.assertIn("Simulated API read failure", result.stderr)


if __name__ == "__main__":
    unittest.main()
