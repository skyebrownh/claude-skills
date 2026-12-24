# Workflow facts

<!--
Facts about this project that Skye's personal skills (/ship-issue, /merge) read,
so the skills themselves stay the same in every project. Written by
/setup-project; edit by hand any time. Keep each section's heading exactly as
it is: the skills find facts by heading.
-->

## Process version

<!-- Which version of Skye's process this project is set up for. Change it only through /setup-project, which applies the migrations that bring a project up to date. -->

7

## Default branch

`main`

## Checks before committing

<!-- Every command must pass before /ship-issue commits. One per line. -->

```sh
bash tests/test_install.sh
python3 -m unittest discover -s tests
```

## Manual test setup

<!-- What Skye does before trying a change by hand, and anything to undo afterwards. /handover starts its manual test steps from here. -->

There is no trial before merging. For a skill change, `/plan-issue` writes "Nothing to try by hand", and `/handover` writes only that under Manual test steps, with no setup, steps or undo, whatever the plan says the work does. A new skill also gets one line: after merging, run `./install.sh <name>`. Problems found later become bug issues.

## Pull requests

- Template: `.github/pull_request_template.md`
- Copy the issue's milestone and labels onto the PR: yes (the repo has no milestones, so in practice labels only)

## Merging

- Single-issue PR: squash, subject `<issue title> (#<PR>)`
- Parent PR: rebase
- Merging deploys: no
- Where it deploys: nowhere. But installed skills are symlinks into this folder, so once `/merge` updates `main` here, every project runs the merged version.
