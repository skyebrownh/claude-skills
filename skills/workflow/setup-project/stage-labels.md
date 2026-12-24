# Set up the stage labels

`setup-project` follows this for a new `workflow.md`, and for migration 7. It changes GitHub rather than files, so it needs the same approval as the file edits: show what it will do with them, and run nothing before Skye approves. What the labels mean, and how to run the script, is in [stages.md](../ship-issue/stages.md).

## 1. Work out each open issue's stage

Skills read the label, so work already under way would look unplanned without one.

```sh
git fetch origin
gh api --paginate 'repos/{owner}/{repo}/issues?state=open&per_page=100' --jq '.[] | select(.pull_request | not) | {number, title, labels: [.labels[].name], children: .sub_issues_summary.total}'
gh pr list --state open --json number,headRefName,isDraft
git branch -a --format='%(refname:short)'    # <N>-<slug>, or origin/<N>-<slug>, is issue N's
```

Leave an issue that already has a `stage:` label. Give each other one the first row that fits:

| How it's recognised | Stage |
| --- | --- |
| it has children | none |
| a child folded into its parent's branch (steps 1 to 4 of [finding-the-parent.md](../ship-issue/finding-the-parent.md); where they say to stop, this row doesn't fit) | `in-review` |
| an open draft PR from its branch | `needs-you` |
| any other open PR from its branch | `in-review` |
| a branch whose tip passed ([review-status.md](../ship-issue/review-status.md)) | `needs-you` if its latest handover lists any item under Needs you, else `in-review` |
| a branch with commits of its own: `git log --oneline <base>..<branch>` prints some, the base being the parent's branch for a child of a "one PR" parent, else `origin/<default branch>` | `building` |
| a plan ([finding-the-plan.md](../plan-issue/finding-the-plan.md)) | `planned` |
| anything else | none |

This step is done when every open issue has a stage or "none".

## 2. Show the list, then apply it

Show Skye one line per issue: its number, title and stage. She can correct any of them.

After she approves, create the labels, then label each issue that has a stage:

```sh
python3 <path to stage.py> create-labels
python3 <path to stage.py> set <N> planned     # first for every one: the script refuses a jump from no label
python3 <path to stage.py> set <N> <stage>     # only when its stage is past planned
```

**`create-labels` fails** (no GitHub repo yet, or no access): stop and report it. For a migration, leave **Process version** as it was, so the project still reads as behind.

**A `set` fails:** stop and report it, naming the issues not yet labelled. Leave **Process version** as it was here too: running `setup-project` again skips the issues already labelled.

This step is done when the four labels exist and each issue on the list has its label.
