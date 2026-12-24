# Publishing a handed-over branch

Pushing a branch, recording its review status and opening its pull request, or folding a child into its parent's branch. Two skills follow this file, so the steps can't drift apart: `handover`, once its comment is posted, and `/ship-issue`, for opening a PR that didn't open or shipping a reviewed branch by hand. Put each step below on the task list.

**What this may do:** push an issue's branch, record its status, open or update its pull request, and fold a child into its parent's branch, which pushes the parent's branch and deletes the child's on GitHub. **Never** push the default branch, force-push or merge: merging can deploy, and it needs `/merge` or Skye's OK in chat.

You need the project's **Default branch**, **Checks before committing**, **Pull requests** and **Merging** from `.claude/workflow.md`, the issue's number and branch, and its latest handover comment ([finding-the-plan.md](../plan-issue/finding-the-plan.md) says which comments count, for #P and children too). A parent's branch needs no comment of its own right after a fold, because the children's cover it. Find out whether the issue is a parent, a child or neither with [finding-the-parent.md](finding-the-parent.md).

**The commit being published must be reviewed.** On a branch `handover` has just reviewed, the tip must still be the commit that run reviewed: if it has moved, run `handover` again. Any other branch, such as one `/ship-issue` publishes or a parent's after its last fold, must have passed ([review-status.md](review-status.md)).

## 1. Check before pushing

Push or fold nothing, and say why, if:

- **It's a parent's branch that nobody reviewed:** `handover` hasn't just reviewed it, and its tip hasn't passed ([review-status.md](review-status.md)). It holds a fix or a merge nobody has reviewed: run `handover` on the branch.
- **The issue is blocked by an open issue,** or **more than one branch matches `<N>-*`.** Step 2 of [SKILL.md](SKILL.md) has both checks, including which sibling blockers don't count. The link says this work depends on the other landing first, and with two branches there's no telling which one is meant.
- **GitHub's copy of the branch has commits this one lacks.** It was pushed from somewhere else, so a push would be refused, and forcing it would throw that work away. Check every branch you're about to push (for a fold, the child's and the parent's):

  ```sh
  git fetch origin
  git ls-remote --heads origin <branch>                 # prints nothing: never pushed, so nothing to compare
  git merge-base --is-ancestor origin/<branch> <branch> # fails: GitHub is ahead
  ```

For a blocker, ship it first. For two branches, ask Skye which is meant. For GitHub being ahead, bring those commits in (`git switch <branch> && git pull --ff-only`, then switch back). Then run `handover` again, or `/ship-issue <N>` if the tip has already passed.

This step is done when every check passes.

## 2. Draft or ready

A handover's **Needs you** holds what Skye still has to decide. A **draft** pull request is one GitHub won't merge until it's marked ready, so:

- **Needs you lists any item:** the PR is a draft.
- **Needs you says "None":** the PR is ready.

A parent's PR is a draft if any handover that **counts** lists an item:

- **#P has no handover of its own:** each folded child's latest one counts.
- **It has one:** its latest counts, because it reviewed the whole branch. It carries over whatever was still open (see `handover`), so it replaces the handover of every child folded before it, and an item fixed on #P's branch stops holding the PR in draft. A child folded after the commit it covers still counts too: run step 4 of [finding-the-parent.md](finding-the-parent.md) with that commit in place of the default branch. Expand the commit first, with `git rev-parse --verify --quiet '<id>^{commit}'`: if it doesn't resolve, stop and offer `handover` again, because an empty result would wrongly read as no later children.

This step is done when you know which the PR should be.

## 3. Push or fold

| The branch is | What to do |
| --- | --- |
| a single issue, or a child of a "one PR per child" parent | Push it (below), then step 4. |
| a child of a "one PR" parent, with Needs you "None" | Push it (below), then [parent-pr.md](parent-pr.md), "Fold a child". |
| a child of a "one PR" parent, with open items, from `handover` | Push it (below), and stop there. The branch stays until they're resolved, or Skye runs `/ship-issue <C>` to fold it as it is. |
| a child of a "one PR" parent, from `/ship-issue` | Fold it: she typed the command, so open items are her call. |
| the parent's own branch | From a `handover` of that branch, push it (below) first, even with children still to fold. Then [parent-pr.md](parent-pr.md), "Open or update the parent PR". |

```sh
git push -u origin <branch>
```

`-u` sets the branch's upstream, so it tracks its own branch on GitHub. A push to a branch with an open PR adds the new commits to it.

**For a branch `handover` just reviewed, record the status** on the pushed tip ([review-status.md](review-status.md)), straight after the push. `/ship-issue` records none for a branch, because it reviews nothing; a fold records its own ([parent-pr.md](parent-pr.md)).

**Then, also only for a branch `handover` just reviewed, set the issue's stage** ([stages.md](stages.md)): `needs-you` if the handover's Needs you lists any item, else `in-review`. A parent's branch gets none. Waiting until the status is recorded means a failed push leaves the issue `stage:building`.

**The push fails:** report what git said, and stop, recording nothing. Never force it. Once the cause is fixed, running `handover` again retries.

**Steps 4 and 5 are for a push only.** After a fold, or with the branch left alone, stop here. (A fold that was the last one goes on to them for the parent, as parent-pr.md says.)

This step is done when the branch is pushed with its status and stage, or folded, or you know why not.

## 4. Create or update the pull request

**The branch tip must have passed** ([review-status.md](review-status.md)). If it hasn't, open and update nothing, and say why.

Look for one already open: `gh pr list --head <branch> --state open --json number,url,isDraft`.

Write the description to a file in the scratchpad directory. Passing it with `--body-file` keeps quotes and backticks intact. Follow the template named under **Pull requests**. If the template is "none", use these same parts as headings:

- `Closes #N` on the first line, so merging closes the issue. For a child, `Part of #P` on the next line, so the PR links back to the parent.
- **Needs you,** only when the handover lists items: each one with its recommendation, so Skye sees on the PR why it's a draft.
- **What changed:** taken from the handover comment, with each file and a short note.
- **Differences from the approved plan,** if the issue has a plan ([finding-the-plan.md](../plan-issue/finding-the-plan.md)) and the build differs from it, said plainly.
- **Acceptance criteria:** the issue's checklist copied **word for word**, ticked where done, with the test count on the tests line (e.g. "(238 tests, 3 new)"). Leave anything not done unticked, with a short italic reason.
- **How to test:** the handover's manual test steps.
- **Checklist,** if the template has one: tick what applies, and for anything else leave it unticked with a reason.
- Keep any closing lines the template has, then the PR attribution line from this conversation's instructions.

**None open:** create it, with `--draft` when step 2 says so:

```sh
gh pr create --title "<issue title>" --body-file <file> --base <default branch> --head <branch> [--draft]
```

If **Pull requests** says to copy the milestone and labels, add `--milestone "<issue's milestone>"` and a `--label <label>` for each of the issue's labels except `stage:` ones, which describe the issue and not the PR.

**One is open:** rewrite its description from the latest handover, so it matches what's on the branch now. Edits made to the description by hand are replaced.

```sh
gh pr edit <PR> --body-file <file>
gh pr ready <PR>          # should be ready, and is a draft
gh pr ready <PR> --undo   # should be a draft, and is ready
```

This step is done when the PR is open, its description matches the latest handover, and it's a draft or ready as step 2 says.

## 5. Check the pull request

```sh
gh pr view <PR> --json number,url,isDraft,mergeable,mergeStateStatus
```

`mergeable` can read `UNKNOWN` for a few seconds after a PR is created or pushed to. Check again shortly rather than reporting it as a problem.

This step is done when you have the PR's link, whether it's a draft, and whether GitHub says it can merge.
