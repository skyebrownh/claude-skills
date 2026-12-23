---
name: ship-issue
description: Push one or more issues' committed, handed-over branches and open their pull requests, or fold a child into its parent's branch when the parent ships as one PR. Running /ship-issue is Skye's approval to push. Use only when Skye types /ship-issue.
disable-model-invocation: true
argument-hint: "[<N> …] (none: the current branch's issue)"
---

# Ship issues' branches

Skye typed `/ship-issue $ARGUMENTS`. **That is her approval to push** each issue's branch and open or update its pull request, or, for a child whose parent ships as one PR, to fold its branch into the parent's branch. A passing handover does this by itself, so this command is for retrying a push that failed, folding a child that still has items under Needs you, or shipping a branch by hand. **Never merge.** Merging can deploy, and it needs `/merge` or her OK in chat.

The approval arrives as a typed command, possibly in a new session, so **check everything first**. Stop at the first problem, say what's wrong and what to do, and don't fix problems silently. Put each step below on the task list.

## 0. Read the project's facts

Read `.claude/workflow.md` at the repo root. You need these sections: **Default branch**, **Checks before committing**, **Pull requests** and **Merging**.

- **It's missing, or a section you need still holds `<placeholders>`:** stop and say to run `/setup-project` first. Don't guess the commands.
- **The project is on an older version of the process:** its version is the number under **Process version** (1 if that section is missing), and the current version is the newest heading in [setup-project's migrations.md](../setup-project/migrations.md). If the project's is lower, stop. Name each migration it's missing and say to run `/setup-project`, which applies them. Running on an old setup could follow facts that no longer mean what this skill expects.
- If the project's CLAUDE.md disagrees with `workflow.md`, stop and ask which is right.

This step is done when you have all four sections.

## 1. Work out which issues

- **Numbers were given:** ship those issues, in the order given.
- **No number:** use the current branch's issue, the number its name starts with (`<N>-<slug>`, from `git branch --show-current`). **On the default branch, or a branch whose name doesn't start with a number,** stop and ask which issue to ship.

This step is done when you have the list of issues, in order.

## 2. Check every issue before shipping any

Run `git status --porcelain` once. **Anything is uncommitted or untracked:** stop. `/ship-issue` switches branches, which would carry those changes along, and only committed, handed-over work ships. Ask Skye what they are.

Then, for each issue, run `gh issue view <N> --json title,state,milestone,labels,body,comments`, and stop if:

- **It isn't open.**
- **It's blocked by an open issue:** `gh api repos/{owner}/{repo}/issues/<N>/dependencies/blocked_by --jq '.[] | select(.state == "open") | "#\(.number) \(.title)"'`. Ignore a blocker that is a sibling under the same "one PR" parent and is either already folded into the parent's branch (step 4 of [finding-the-parent.md](finding-the-parent.md)) or earlier in this list: it stays open until the parent's PR merges. Name any other open blocker, because the link says this work depends on it landing first.

### What kind of issue it is

Use [finding-the-parent.md](finding-the-parent.md), and stop where it says to.

| #N is | Ships as | What to do |
| --- | --- | --- |
| a parent | one PR | Its PR: [parent-pr.md](parent-pr.md), "Open or update the parent PR". |
| a parent | one PR per child | Stop. Its children each ship on their own; ship them by number. |
| a child of #P | one PR (#P's) | A fold: [parent-pr.md](parent-pr.md), "Fold a child". |
| a child of #P | one PR per child (#P's) | Carry on below. The PR also says `Part of #P`. |
| neither | | Carry on below, as a single issue. |

Then, before looking for any branch:

- **A child to fold is already folded** (step 4 of [finding-the-parent.md](finding-the-parent.md)): stop. Its branch was deleted by the fold, so a fix to it is an ordinary commit on the parent's branch, handed over from there.
- **A parent:** list its children (`gh api --paginate repos/{owner}/{repo}/issues/<P>/sub_issues --jq '.[] | "#\(.number)\t\(.state)\t\(.title)"'`). Stop if a child is neither folded nor earlier in this list, and name each one: it needs a handover, which folds it when nothing needs Skye, or `/ship-issue <C>`. If one of them is closed (shipped some other way, or dropped), ask whether to leave it out of this PR.

### For every issue that isn't a parent

- **Its branch:** the local branch matching `<N>-*` (`git branch --list '<N>-*'`). **None:** stop, because there's nothing committed to ship. **More than one:** ask which.
- **Its handover,** as [finding-the-plan.md](../plan-issue/finding-the-plan.md) defines it. Its **Covers** line names a commit id (older handovers give a short and a full one; use the full one, which can't be ambiguous). Expand it with `git rev-parse --verify --quiet '<id>^{commit}'`, and compare the result with `git rev-parse <branch>`.
  - **No handover comment:** stop. Without one there's no sign Skye reviewed the work. Offer to run `/handover`, and wait for her to review it and run `/ship-issue` again.
  - **It doesn't expand** (no output: the commit isn't here, or the short id matches several): stop, and offer to run `/handover` again, so the new comment names a commit git can find.
  - **It covers another commit:** stop. The branch has moved on since the handover, so Skye may not have seen the newest commits. Offer to run `/handover` again.

Only the comment counts, never this conversation, so `/ship-issue` works the same from any session.

### Open PRs and conflicts between branches

- **Its open PR:** for each branch to push (every issue except a fold), `gh pr list --head <branch> --state open --json number,url`. A branch with one already open was pushed before, and is now carrying a revision or a conflict fix, so step 4 pushes it and rewrites its description.
- **Branches that will conflict with each other:** when two or more branches will be pushed as PRs, dry-run merge each pair:

  ```sh
  git merge-tree --write-tree --name-only --no-messages <branch a> <branch b>
  ```

  It merges in memory and changes nothing. Exit code 1 means they conflict, and the lines after the first (a tree id) name the conflicting files. Note each pair and its files, but don't stop: both can still ship, and once the first merges, `/merge` fixes the second on its branch.

This step is done when every issue passes, and you know each one's kind, branch, handover and open PR, and any pairs that conflict.

## 3. Re-run the checks on each branch

Note the branch this folder is on (`git branch --show-current`). For each issue that isn't a parent:

```sh
git switch <branch>
<every command under Checks before committing, in order>
git switch <the branch you noted>
```

Note the test count for the PR. If any command fails or reports a problem, switch back, **stop**, and report it. Nothing has been pushed or folded yet.

This step is done when every branch passes and this folder is back on its branch.

## 4. Publish each issue, in order

Follow [publishing.md](publishing.md) for each one. Steps 0 to 3 above are the by-hand checks: the handover covers the tip, the checks pass, and conflicts between branches are named.

This step is done when every issue to fold is folded, and every other branch is pushed and has a PR open.

## 5. Hand back

Report briefly, for each issue:

- **a PR:** the branch pushed, the PR link (and whether it's new or was already open, and a draft or ready), its milestone and labels, whether GitHub says it can merge, and any criterion left unticked, with why;
- **a fold:** the fold commit (short id and title) on the parent's branch, and which children still have no fold.

Then name each pair from step 2 that will conflict, with its files, and say that the second to merge will need a fix after the first lands, which `/merge` makes.

Then say what merging will do, from **Merging**. For a child of a `one PR per child` parent, add that merging closes the child, and that its parent closes once its last child merges. If merging deploys, say so plainly, even when a PR doesn't change the running app. Skye approves with `/merge <PR#>` or by saying so in chat.

This step is done when every issue is reported. Then stop. Don't merge.
