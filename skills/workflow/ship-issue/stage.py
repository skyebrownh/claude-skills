#!/usr/bin/env python3
"""Change an issue's stage label, the only way the workflow skills do it.

    stage.py set <N> <stage>   give issue N that stage, removing any other
    stage.py clear <N>         remove it, for an issue that became a parent
    stage.py create-labels     create or update the labels in this repo

Run from inside the project, so `gh` picks up its repo (see stages.md).
"""

import json
import subprocess
import sys

PREFIX = "stage:"
# Each stage's label colour and description, as GitHub shows them.
STAGES = {
    "planned": ("c5def5", "Planned, ready to build"),
    "building": ("fbca04", "A build is under way, or stopped part-way"),
    "needs-you": ("d93f0b", "Handed over, with items that need you"),
    "in-review": ("0e8a16", "Handed over, ready for review"),
}


class Refused(Exception):
    """A change the script won't make, with the reason."""


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout


def stage_labels(issue):
    return [label["name"] for label in issue["labels"] if label["name"].startswith(PREFIX)]


def read_issue(number):
    return json.loads(gh("api", f"repos/{{owner}}/{{repo}}/issues/{number}"))


def check_is_an_open_issue(number, issue):
    # The issues API also answers for pull requests.
    if "pull_request" in issue:
        raise Refused(f"#{number} is a pull request, and only issues have stages.")
    # A closed issue keeps its last label: being closed already says it's done.
    if issue["state"] != "open":
        raise Refused(f"#{number} is closed, so its stage no longer changes.")


def is_parent(issue):
    return issue["sub_issues_summary"]["total"] > 0


def set_stage(number, stage):
    if stage not in STAGES:
        raise Refused(f"Unknown stage '{stage}'. The stages are: {', '.join(STAGES)}.")
    issue = read_issue(number)
    check_is_an_open_issue(number, issue)
    if is_parent(issue):
        raise Refused(f"#{number} is a parent, which holds no work of its own.")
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


def clear_stage(number):
    issue = read_issue(number)
    check_is_an_open_issue(number, issue)
    # Becoming a parent is the only reason to lose a stage. Anything else would
    # read as waiting for a plan.
    if not is_parent(issue):
        raise Refused(f"#{number} isn't a parent, so it keeps its stage.")
    old = stage_labels(issue)
    if old:
        gh("issue", "edit", number, "--remove-label", ",".join(old))


def create_labels():
    for stage, (colour, description) in STAGES.items():
        # --force updates a label that already exists, so a re-run is safe.
        gh("label", "create", PREFIX + stage, "--color", colour,
           "--description", description, "--force")


# Each command, and how many arguments it takes.
COMMANDS = {"set": (set_stage, 2), "clear": (clear_stage, 1), "create-labels": (create_labels, 0)}


def main(args):
    run, count = COMMANDS.get(args[0] if args else None, (None, None))
    if run is None or len(args) - 1 != count:
        sys.exit(f"Usage:{__doc__}")
    try:
        run(*args[1:])
    except Refused as refusal:
        sys.exit(f"Refused: {refusal}")
    except subprocess.CalledProcessError as error:
        sys.exit(f"gh failed: {error.stderr.strip()}\n"
                 "If a stage label is missing from this repo, run /setup-project.")


if __name__ == "__main__":
    main(sys.argv[1:])
