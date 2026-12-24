---
name: plan-issue
description: Turn an issue into a plan posted on the issue as `## Plan`, asking only the high-impact questions first. Use when Skye asks to plan or replan an issue, or after /draft-issue creates issues she wants planned.
argument-hint: "<N> [<N> …]"
---

# Plan an issue

Turn each issue into a finished plan and post it on the issue, where `/build` reads it. There's no plan to approve in the chat: Skye reads it on the issue, and typing `/build` approves it. So a plan is posted only once nothing in it is open. This skill never builds and never creates a branch, because `/build` makes the branch when the build starts.

Check every issue first, and stop at the first problem, saying what's wrong and what to do. Put each step below on the task list.

## 0. Read the project's facts

Read `.claude/workflow.md` at the repo root, if it exists. The plan's test section uses **Checks before committing** and **Manual test setup**.

**It's missing, or a section still holds `<placeholders>`:** carry on without it, and say in the plan that the checks come from `/setup-project`. Planning needs no project facts to be right, unlike building or shipping.

This step is done when you know the checks and manual setup, or that there are none.

## 1. Check each issue

For each issue, run `gh issue view <N> --json number,title,state,body,comments`. Then:

- **It isn't open:** stop, and ask whether Skye meant another issue.
- **It's a parent** (step 1 of [finding-the-parent.md](../ship-issue/finding-the-parent.md)): stop, and say to plan its children. A parent holds no work of its own, so there's nothing to plan.
- **It already has a plan** ([finding-the-plan.md](finding-the-plan.md)): ask Skye whether to replan it, naming her comments since the latest one, unless she has just asked for a replan. A new plan is a new comment, and the latest one counts.
- **It's blocked by an open issue** (`gh api repos/{owner}/{repo}/issues/<N>/dependencies/blocked_by --jq '.[] | select(.state == "open") | "#\(.number) \(.title)"'`): name each blocker, and carry on. A plan can be written before its blocker lands; `/build` is what waits for it.

That file also says which comments are **hers**, the only ones that correct the issue or the plan. A later comment wins over an earlier one.

This step is done when every issue is open and not a parent, Skye has answered about any existing plan, and you've named any blockers.

## 2. Read everything the plan rests on

For each issue, read:

- **the issue and its comments,** for the directive, the acceptance criteria and what her comments change;
- **its parent, if it has one** (step 1 of [finding-the-parent.md](../ship-issue/finding-the-parent.md)): the directive, the `**Ships as:**` line, and the sibling issues, whose work is out of scope here;
- **the SPEC.md requirements the issue cites,** if the project has a SPEC.md;
- **CLAUDE.md,** for the project's standards;
- **the code the work affects,** through read-only Explore subagents on the `sonnet` model, so the files stay out of this conversation and several areas can be read at once. Their reports decide every file the plan names, so they get the stronger of the two cheap models.

This step is done when you can name every file the work changes, and why.

## 3. Weigh the approaches

First ask two questions, in order: does the codebase already have this, and if not, does the standard library cover it? Reuse what does, and name it under the plan's **Files**, in the entry for the file that will use it, so `/build` calls it rather than writing it again.

- **Non-trivial work** (more than one reasonable way to do it): sketch two approaches, each with its trade-offs, and recommend one, with the reason. The choice between them is one of step 4's decisions.
- **Trivial work** (one obvious way): say in one line why one approach is enough.
- **A decision that needs a prototype** to settle (how a screen feels, whether a library fits): recommend the prototype, saying what it would answer, and leave it unbuilt. Building it is separate work for Skye to start.

This step is done when you know what each issue reuses, if anything, and each has either two approaches and a recommendation, or a line on why one is enough.

## 4. Settle the decisions

Follow `grilling` **high-impact only**: ask what meets its bar, and adopt your recommended answer for everything else, the choice of approach included. Each adopted choice goes in the plan's **Decided without you**.

**Criterion edits:**

- **Make without asking** an edit Skye asked for in a comment, and a rewording that leaves an item's meaning as it was.
- **Always ask** before adding, dropping or altering a criterion on your own judgement, because that changes what gets built.

The same goes for the rest of the issue's body.

Ask in the chat, with just enough about the work for each question to make sense on its own. **With several issues,** number the questions per issue (6.1, 7.1), so Skye can answer them all in one reply.

This step is done when every decision is answered or adopted.

## 5. The plan's format

```markdown
## Plan

### Decided while planning

1. <Each question Skye answered, with her answer.>

### Decided without you

- <Each adopted choice, with its reason, or "None".>

### Approach

<Only when there were two: the one chosen, the one left, and why.>

### Files

1. **`<path>`** (<new, or what changes>): <what, and why>.

### Tests

- <Each behaviour `tdd` will build, phrased so it can be observed, e.g. "a closed month rejects new bookings".>
- **Seams:** <the public paths each behaviour is tested through>.
- **Checks:** <each command under Checks before committing, with the expected result>.
- **By hand:** <what Skye will try once it's built, starting from Manual test setup, or "Nothing to try by hand">.

### Test data

<Changes to fixtures, seed files or test settings, or "None".>

### Left out

- <What this issue deliberately doesn't do, and where it goes instead.>

### Criterion edits

<Only if the issue's body changes: each edit, old and new wording, and why.>
```

The plan names no branch, because `/build` makes it.

This step is done when every section that applies is filled in (Decided while planning, Approach and Criterion edits only when there's something to say), with no `<placeholders>` left.

## 6. Post it

For each issue with nothing left open:

1. Write its plan to a file in the scratchpad, without writing it out in the chat, and post it: `gh issue comment <N> --body-file <file>`.
2. **Criterion edits,** or other changes to the body: write the issue's new body to a file in the scratchpad, and apply it: `gh issue edit <N> --body-file <file>`.
3. Set the issue's stage to `planned` ([stages.md](../ship-issue/stages.md)). On a replan of an issue that was further along, this moves it back.

This step is done when every plan is posted, every edit is on its issue, each issue is `stage:planned` or you know why not, and you have each comment's link.

Hand back with each plan comment's link and only what needs Skye: a question still waiting, an open blocker, a prototype the plan recommends, or a command that failed. Then suggest `/build <N>` for each planned issue, and stop: only Skye starts a build.
