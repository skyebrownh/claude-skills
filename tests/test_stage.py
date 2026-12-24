"""Tests for skills/workflow/ship-issue/stage.py.

The script is run as a command, the way skills run it, with a fake `gh` first on
PATH. The fake keeps its "repo" in a JSON file, so no real GitHub repo is touched.
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/workflow/ship-issue/stage.py"

STAGE_LABELS = ["stage:planned", "stage:building", "stage:needs-you", "stage:in-review"]

FAKE_GH = """
import json, os, sys

path = os.environ["FAKE_GH_STATE"]
with open(path) as f:
    state = json.load(f)
args = sys.argv[1:]

def fail(message):
    print(message, file=sys.stderr)
    sys.exit(1)

def option(name):
    return [args[i + 1] for i, arg in enumerate(args) if arg == name]

if state["broken"]:
    fail("HTTP 502: Bad Gateway")
if args[0] == "api":
    number = args[1].rsplit("/", 1)[1]
    issue = state["issues"].get(number) or fail("HTTP 404: Not Found")
    print(json.dumps(issue))
    sys.exit(0)

if args[:2] == ["issue", "edit"]:
    issue = state["issues"][args[2]]
    names = [label["name"] for label in issue["labels"]]
    for label in option("--add-label"):
        if label not in state["repo_labels"]:
            fail(f"could not add label: '{label}' not found")
        if label not in names:
            names.append(label)
    removed = [name for value in option("--remove-label") for name in value.split(",")]
    issue["labels"] = [{"name": n} for n in names if n not in removed]
elif args[:2] == ["label", "create"]:
    if args[2] in state["repo_labels"] and "--force" not in args:
        fail("label already exists")
    if args[2] not in state["repo_labels"]:
        state["repo_labels"].append(args[2])
else:
    fail(f"fake gh does not know: {args}")

state["edits"] += 1
with open(path, "w") as f:
    json.dump(state, f)
"""


def issue(*labels, state="open", children=0, pull_request=False):
    """An issue as GitHub's REST API returns it, cut to what the script reads."""
    data = {
        "state": state,
        "labels": [{"name": name} for name in labels],
        "sub_issues_summary": {"total": children},
    }
    if pull_request:
        data["pull_request"] = {}
    return data


class StageTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        gh = self.folder / "gh"
        gh.write_text(f"#!{sys.executable}\n{FAKE_GH}")
        gh.chmod(0o755)
        self.state_file = self.folder / "state.json"
        self.github({})

    def github(self, issues, repo_labels=STAGE_LABELS, broken=False):
        """Set what the fake GitHub repo holds."""
        self.state_file.write_text(json.dumps({
            "issues": issues, "repo_labels": list(repo_labels),
            "broken": broken, "edits": 0,
        }))

    def read(self):
        return json.loads(self.state_file.read_text())

    def labels(self, number):
        return sorted(label["name"] for label in self.read()["issues"][str(number)]["labels"])

    def stage(self, *args):
        env = dict(os.environ, FAKE_GH_STATE=str(self.state_file),
                   PATH=f"{self.folder}{os.pathsep}{os.environ['PATH']}")
        return subprocess.run([sys.executable, str(SCRIPT), *args],
                              env=env, capture_output=True, text=True)

    def assert_ok(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)

    def assert_refused(self, result, reason):
        """It failed, said why, and edited nothing."""
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(reason, result.stderr)
        self.assertEqual(self.read()["edits"], 0)


class SetStage(StageTest):
    def test_labels_a_new_issue_planned_and_keeps_its_other_labels(self):
        self.github({"7": issue("bug")})
        self.assert_ok(self.stage("set", "7", "planned"))
        self.assertEqual(self.labels(7), ["bug", "stage:planned"])

    def test_replaces_the_old_stage_label(self):
        self.github({"7": issue("bug", "stage:planned")})
        self.assert_ok(self.stage("set", "7", "building"))
        self.assertEqual(self.labels(7), ["bug", "stage:building"])


class Moves(StageTest):
    def test_allows_each_move_and_leaves_one_stage(self):
        moves = {
            "planned": [None, "building", "needs-you", "in-review"],
            "building": ["planned", "needs-you", "in-review"],
            "needs-you": ["planned", "building", "in-review"],
            "in-review": ["planned", "building", "needs-you"],
        }
        for new, olds in moves.items():
            for old in olds:
                with self.subTest(old=old, new=new):
                    self.github({"7": issue(*([f"stage:{old}"] if old else []))})
                    self.assert_ok(self.stage("set", "7", new))
                    self.assertEqual(self.labels(7), [f"stage:{new}"])

    def test_refuses_to_build_or_review_an_unplanned_issue(self):
        for new in ["building", "needs-you", "in-review"]:
            with self.subTest(new=new):
                self.github({"7": issue("bug")})
                self.assert_refused(self.stage("set", "7", new), "isn't planned")

    def test_setting_the_current_stage_again_edits_nothing(self):
        self.github({"7": issue("stage:building")})
        self.assert_ok(self.stage("set", "7", "building"))
        self.assertEqual(self.read()["edits"], 0)

    def test_an_issue_with_two_stages_ends_with_one(self):
        self.github({"7": issue("stage:planned", "stage:building")})
        self.assert_ok(self.stage("set", "7", "building"))
        self.assertEqual(self.labels(7), ["stage:building"])


class Refusals(StageTest):
    def test_refuses_an_unknown_stage(self):
        self.github({"7": issue("stage:planned")})
        self.assert_refused(self.stage("set", "7", "done"), "Unknown stage")

    def test_refuses_issues_that_get_no_stage(self):
        cases = {
            "closed": issue("stage:planned", state="closed"),
            "parent": issue(children=2),
            "pull request": issue(pull_request=True),
        }
        for reason, data in cases.items():
            with self.subTest(reason):
                self.github({"7": data})
                self.assert_refused(self.stage("set", "7", "planned"), reason)


class Clear(StageTest):
    def test_removes_the_stage_from_an_issue_that_became_a_parent(self):
        self.github({"7": issue("bug", "stage:planned", "stage:building", children=2)})
        self.assert_ok(self.stage("clear", "7"))
        self.assertEqual(self.labels(7), ["bug"])

    def test_edits_nothing_when_there_is_no_stage(self):
        self.github({"7": issue("bug", children=2)})
        self.assert_ok(self.stage("clear", "7"))
        self.assertEqual(self.read()["edits"], 0)

    def test_refuses_anything_but_a_parent(self):
        cases = {
            "isn't a parent": issue("stage:planned"),
            "pull request": issue("stage:planned", pull_request=True),
        }
        for reason, data in cases.items():
            with self.subTest(reason):
                self.github({"7": data})
                self.assert_refused(self.stage("clear", "7"), reason)

    def test_keeps_the_last_stage_of_a_closed_issue(self):
        self.github({"7": issue("stage:in-review", state="closed")})
        self.assert_refused(self.stage("clear", "7"), "closed")


class CreateLabels(StageTest):
    def test_creates_the_four_stage_labels_and_can_run_again(self):
        self.github({}, repo_labels=["bug"])
        self.assert_ok(self.stage("create-labels"))
        self.assert_ok(self.stage("create-labels"))
        self.assertEqual(sorted(self.read()["repo_labels"]), sorted(["bug", *STAGE_LABELS]))


class Failures(StageTest):
    def test_a_label_missing_from_the_repo_points_to_setup(self):
        self.github({"7": issue()}, repo_labels=[])
        result = self.stage("set", "7", "planned")
        self.assertEqual(result.returncode, 1)
        self.assertIn("'stage:planned' not found", result.stderr)
        self.assertIn("/setup-project", result.stderr)

    def test_a_failing_gh_call_is_reported(self):
        self.github({"7": issue()}, broken=True)
        result = self.stage("set", "7", "planned")
        self.assertEqual(result.returncode, 1)
        self.assertIn("HTTP 502", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_a_wrong_command_shows_how_to_run_it(self):
        for args in [(), ("set", "7"), ("delete", "7")]:
            with self.subTest(args=args):
                self.assert_refused(self.stage(*args), "Usage")


if __name__ == "__main__":
    unittest.main()
