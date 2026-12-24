# claude-skills

Skye's personal Claude Code skills. README explains what each skill does, how `install.sh` links them, and the folder layout. Read it before changing a skill.

## How work happens here

Every change starts from a GitHub issue, so it has a recorded reason. Its `stage:` label says where it stands ([stages.md](skills/workflow/ship-issue/stages.md)).

1. **Issue.** Skye runs `/draft-issue`, which asks only the high-impact questions, then creates it from a template in `.github/ISSUE_TEMPLATE/` (feature, bug, or parent for work split into child issues), listing what was decided for her.
2. **Plan** with `/plan-issue <N>`: it asks Skye only the high-impact questions, then posts the plan on the issue under `## Plan`, listing what was decided for her.
3. **Build** with `/build <N>`, which approves the latest plan: it makes the branch `<issue#>-<short-slug>` (e.g. `2-issues-and-prs`) and commits on it as the work goes, without pushing. Ideas that come up mid-issue become a new issue, not extra scope.
4. **Hand over** with `/handover`, which posts a `## Handover` comment on the issue for the commit it covers. Revisions are new commits, then a new handover, made in this folder even on another branch. A passing handover then pushes the branch, records a `handover` commit status on the reviewed commit and opens or updates its PR from `.github/pull_request_template.md`, as a draft while anything needs Skye. Then wait for Skye's review.
5. **`/merge <PR#>`** merges the PR, then fixes any other open PR it left conflicting. **`/ship-issue`** is for opening a PR that didn't open or shipping a reviewed branch by hand; a failed push is retried with `/handover`. Only Skye starts `/new-project`, `/draft-issue`, `/build`, `/ship-issue` and `/merge`.

Project facts for these skills (checks, merge style, whether merging deploys) are in `.claude/workflow.md`; update it with `/setup-project`.

## Writing skills

Follow the `writing-skills` skill for every SKILL.md and for this file. Ideas borrowed from someone else's skills are credited in a file of their own in `decisions/` (see `decisions/README.md`), along with any choice worth remembering.

## Tests

```sh
bash tests/test_install.sh
python3 -m unittest discover -s tests
```

These cover `install.sh` (in temporary folders, never the real `~/.claude/skills` or `~/.claude/CLAUDE.md`) and the stage label script (against a fake `gh`, never a real repo). Skills have no other automated tests. Skill changes merge without a trial by hand, in a throwaway or a real project, because each throwaway trial means setting up a GitHub repo. Problems found later become bug issues.

## Switch back to `main` before using skills elsewhere

Installed skills, and the global `~/.claude/CLAUDE.md`, are symlinks into this folder, so whatever branch is checked out here is the version every project runs. Before using skills in another project, run `git switch main` here, so they run the reviewed version rather than half-finished work. Leaving `main` checked out between issues keeps this simple.
