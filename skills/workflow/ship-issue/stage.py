#!/usr/bin/env python3
"""Change an issue's stage label, the only way the workflow skills do it.

Run from inside the project, so `gh` picks up its repo (see stages.md).
"""

import json
import subprocess
import sys

PREFIX = "stage:"


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout


def stage_labels(issue):
    return [label["name"] for label in issue["labels"] if label["name"].startswith(PREFIX)]


def set_stage(number, stage):
    issue = json.loads(gh("api", f"repos/{{owner}}/{{repo}}/issues/{number}"))
    new = PREFIX + stage
    old = [name for name in stage_labels(issue) if name != new]
    # One command adds and removes, so an issue never holds two stages.
    edit = ["issue", "edit", number, "--add-label", new]
    if old:
        edit += ["--remove-label", ",".join(old)]
    gh(*edit)


def main(args):
    _command, number, stage = args
    set_stage(number, stage)


if __name__ == "__main__":
    main(sys.argv[1:])
