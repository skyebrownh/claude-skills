#!/usr/bin/env python3
"""Change an issue's stage label, the only way the workflow skills do it.

Run from inside the project, so `gh` picks up its repo (see stages.md).
"""

import json
import subprocess
import sys

PREFIX = "stage:"
STAGES = ["planned", "building", "needs-you", "in-review"]


class Refused(Exception):
    """A change the script won't make, with the reason."""


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout


def stage_labels(issue):
    return [label["name"] for label in issue["labels"] if label["name"].startswith(PREFIX)]


def read_issue(number):
    return json.loads(gh("api", f"repos/{{owner}}/{{repo}}/issues/{number}"))


def check_takes_a_stage(number, issue):
    # The issues API also answers for pull requests.
    if "pull_request" in issue:
        raise Refused(f"#{number} is a pull request, and only issues have stages.")
    # A closed issue keeps its last label: being closed already says it's done.
    if issue["state"] != "open":
        raise Refused(f"#{number} is closed, so its stage no longer changes.")
    if issue["sub_issues_summary"]["total"] > 0:
        raise Refused(f"#{number} is a parent, which holds no work of its own.")


def set_stage(number, stage):
    if stage not in STAGES:
        raise Refused(f"Unknown stage '{stage}'. The stages are: {', '.join(STAGES)}.")
    issue = read_issue(number)
    check_takes_a_stage(number, issue)
    new = PREFIX + stage
    current = stage_labels(issue)
    # Nothing can be built or reviewed before it's planned. Every other move is
    # real: a replan goes back to planned, and a revision back to building.
    if not current and stage != "planned":
        raise Refused(f"#{number} isn't planned, so it can't be {stage}.")
    if current == [new]:
        return
    old = [name for name in current if name != new]
    # One command adds and removes, so an issue never holds two stages.
    edit = ["issue", "edit", number, "--add-label", new]
    if old:
        edit += ["--remove-label", ",".join(old)]
    gh(*edit)


def main(args):
    _command, number, stage = args
    try:
        set_stage(number, stage)
    except Refused as refusal:
        sys.exit(f"Refused: {refusal}")


if __name__ == "__main__":
    main(sys.argv[1:])
