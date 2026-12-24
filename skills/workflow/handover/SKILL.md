---
name: handover
description: Hand the committed work on an issue's branch over for Skye's review. Runs the project's checks and a fresh-eyes review, posts a `## Handover` comment on the issue that records the exact commit it covers, then pushes the branch, records a `handover` commit status on the reviewed commit and opens or updates its pull request. Use when a build is finished, after a round of revisions has been committed, or when Skye asks for a handover.
argument-hint: "(no arguments; hands over the current branch)"
---

# Hand over an issue's branch

The work on this branch is built and committed. Your job is to check it, then hand it to Skye for review in a fixed format, posted on the issue, then publish it, so she reviews on the pull request. Publishing records a commit status on the reviewed commit ([review-status.md](../ship-issue/review-status.md)), so any session can tell whether the branch has moved since. The comment is for reading.

**This pushes without asking:** the issue's branch and its pull request. For a child of a "one PR" parent it also folds the branch into the parent's, pushes the parent's branch and deletes the child's, here and on GitHub, which may open the parent's PR. It never pushes the default branch, force-pushes or merges.

Check everything first, and stop at the first problem, saying what's wrong and what to do. Put each step below on the task list.

**When `/build` names a worktree** (a parallel build), run every command below in that worktree, not in Skye's folder, so her folder never switches branch under her.

## 0. Read the project's facts

Read `.claude/workflow.md` at the repo root. You need **Default branch**, **Checks before committing**, **Manual test setup**, **Pull requests** and **Merging**.

- **It's missing, or a section other than Manual test setup is missing or still holds a `<placeholder>`:** stop and say to run `/setup-project` first. Don't guess the commands.
- **The project is on an older version of the process:** its version is the number under **Process version** (1 if that section is missing), and the current version is the newest heading in [setup-project's migrations.md](../setup-project/migrations.md). If the project's is lower, stop. Name each migration it's missing and say to run `/setup-project`.
- **Manual test setup is missing:** carry on without it, and say in the hand-back that the section is missing and `/setup-project` adds it.

This step is done when you know the default branch, the checks, and the manual setup (or that there's none).

## 1. Check before doing anything

First work out the **base**, the branch this work is compared with. It's the default branch, except for a child of a "one PR" parent built on its own branch: then it's the parent's branch, so the comparison leaves out siblings already committed there. Find the parent, its **Ships as** and its branch with [finding-the-parent.md](../ship-issue/finding-the-parent.md), stopping where it says to: the base would otherwise be a guess. If this branch *is* the parent's branch, the base is the default branch, and the handover is posted on the parent: that's how fixes made after its children were folded are reviewed.

Then run `git branch --show-current` and `git status --porcelain`. Stop if:

- **The branch is the default branch.** Work is handed over from an issue's branch. Ask Skye which branch to hand over.
- **The branch name doesn't start with an issue number** (`<N>-<slug>`). Ask Skye which issue the work is for.
- **The issue isn't open:** `gh issue view <N> --json title,state,body,comments`. Say so, and ask whether the branch is for a different issue.
- **Anything is uncommitted or untracked** (`git status --porcelain` prints anything). A handover covers committed work only, because the commit it records is what Skye reviews and gets pushed. Commit the work, or ask Skye about a stray file, then run `/handover` again.
- **The branch has no commits of its own:** `git log --oneline <base>..HEAD` prints nothing. There's nothing to hand over.

This step is done when every check passes, and you know the base and have the issue's body and comments.

## 2. Run the checks

Run every command under **Checks before committing**, in order, on the branch tip. Note each result and the test count.

**A command fails or reports a problem:** stop and report it. Fix it within the plan, commit, and run `/handover` again. Post nothing until the checks pass: a handover says the work is ready.

This step is done when every check passes.

## 3. Review it with fresh eyes

Follow `fresh-eyes` in code mode, naming the base (and the worktree, if there is one). Then:

- **Fix** findings within the approved plan: fix each one as its own commit, with a short plain message and the co-author line that this conversation's attribution instructions give. A separate commit lets Skye see each fix, and revert it on its own. Then re-run the checks from step 2. They go under **Fixed**.
- **Fix** findings outside the plan (they need new behaviour): don't fix them. They go under **Needs you**, recommending a new issue that carries fresh-eyes' suggested fix, so that work isn't lost.
- **Needs you:** change nothing. They stay under **Needs you**, with fresh-eyes' recommendation.
- **Dropped:** change nothing. They carry over under **Dropped**, so Skye can overrule your judgement.

**On a parent's branch,** also read the latest handover of each folded child, and #P's previous one, counting only the comments [finding-the-plan.md](../plan-issue/finding-the-plan.md) says to. Carry every item under their **Needs you** into this one, unless a commit has since fixed it or Skye has settled it. This handover replaces theirs when the PR is chosen as draft or ready, so an item left out here is lost without her deciding it.

This step is done when every in-plan Fix finding is fixed, with its commit's short sha, every other finding is under Needs you with a recommendation or under Dropped, and the checks pass on the new tip.

## 4. Write the handover

Run `git rev-parse --short HEAD` for the commit it covers: the branch tip, after any fixes. Publishing records the status on it, after checking it's still the branch tip. Fill in this format:

````markdown
## Handover

- **Branch:** `<branch>`
- **Covers:** `<short sha>`
- **Compared with:** `<base>`

<Only on a re-run: "Replaces the handover for `<its short sha>`." and one line on what the revisions changed.>

### What changed

<One sentence on what the work does.>

- `<path>`: <short note>

### Test results

- `<command>`: <passed, with the count>
- Tests the plan didn't foresee: <each one and the behaviour it covers, or "None">

### Fresh-eyes review

**Needs you**

1. **Finding:** <finding> (`<file:line or section>`, <reviewer>). <Trade-off, or for a finding outside the plan, why it needs new behaviour.>
   - ➡️ **Recommend:** <what to do; for a finding outside the plan, a new issue, with the suggested fix>.

**Fixed**

1. **Finding:** <finding>.
   - ✅ **Fix:** <how it was resolved, and why that way> (`<short sha>`).

**Dropped**

- **<Reviewer>:** <finding>.
  - **Why:** <why it's wrong, or for a repeat, why it isn't merged>.

### Manual test steps

1. <What Manual test setup says to do before the steps.>
2. <What to do.> You should see <what>.
3. <What Manual test setup says to undo afterwards, if anything.>
````

- **What changed has one line per file,** saying what changed in it, not how. Files with the same change share a line (`` `a.md`, `b.md`: point to the new file ``). The diff holds the detail.
- **Needs you comes first,** because it's what Skye has to act on. Write "None" under an empty Needs you, Fixed or Dropped, so she can see it was checked.
- **Headings, bold and lists only,** because the findings are copied from fresh-eyes' report, which uses only those. Each finding's answer sits on its own indented line.
- **Emoji mark the answers,** so Skye finds them at a glance: ➡️ on each Recommend, ✅ on each Fix (done, unlike fresh-eyes' 🔧 Suggested fix). Dropped's Why gets none, because it needs nothing from her.
- **Files are plain paths.** The handover is posted before anything is pushed, so a link to the file on GitHub could be broken.
- **Manual test steps** cover what the plan says the work does, including its stop conditions and error paths, each with what Skye should see.
- **No Manual test setup in `workflow.md`:** start the steps from what the project's README says about running it, and add a line under the steps saying the section is missing.

This step is done when every section is filled in, with no `<placeholders>` left.

## 5. Post it

Write the handover to a file in the scratchpad and post that file on the issue, without asking first: it's a record of what was handed over, and Skye reviews it after it's posted. Don't show the handover's text in chat: the comment is the record publishing reads, and a copy in chat is noise.

```sh
gh issue comment <N> --body-file <file in the scratchpad>
```

The latest handover is the one that counts ([finding-the-plan.md](../plan-issue/finding-the-plan.md)), so after each round of revisions, run `/handover` again rather than editing an old comment.

This step is done when the comment is posted and you have its link.

## 6. Publish it, then hand back

Follow [publishing.md](../ship-issue/publishing.md). It pushes the branch, records the status, sets the issue's stage label and opens or updates its PR, as a draft while anything is under Needs you, or folds a child into its "one PR" parent's branch. A push that fails, or a check before pushing that doesn't pass, leaves the comment posted but no status, so nothing treats the commit as reviewed: report why, and that running `/handover` again retries.

This step is done when the branch is published, or you know why it wasn't.

Hand back in one short paragraph: "Handover posted: <link>. Checks: <passed, N tests>. Needs you: <N items, or None>. PR: <link> (draft or ready)." In place of the PR, say what happened: folded into the parent's branch (with which children are left, or, after the last one, the parent's PR link and draft or ready), pushed and kept on its own branch for the open items, not pushed (so no status was recorded) and why, or pushed with the status not recorded and why. Add anything step 0 found missing, and any stage label that couldn't be set, as a last sentence. Then stop: Skye reviews, and asks for revisions, or runs `/merge <PR#>`.
