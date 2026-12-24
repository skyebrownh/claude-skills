---
name: draft-issue
description: Turn one idea, or several, into GitHub issues from the project's templates (a parent with children for bigger work), asking only the high-impact questions, then creating them without showing drafts. Use only when Skye types /draft-issue.
disable-model-invocation: true
argument-hint: "<one idea or several>"
---

# Draft issues from ideas

Skye typed `/draft-issue $ARGUMENTS`. **That is her approval to create the issues.** There's no draft to approve: once her answers are in (step 4), write the issues and create them. Creating an issue publishes it and notifies anyone watching the repo, so every question is settled before the first one is created.

Check everything first, and stop at the first problem, saying what's wrong and what to do. Put each step below on the task list.

This skill needs no `.claude/workflow.md`: the templates, labels and SPEC.md are found by looking, so it works in a new project before `/setup-project` has run.

## 1. Split into ideas

Break `$ARGUMENTS` into separate ideas, one change each:

- **Number each idea** and restate it in one plain line, so Skye can see how you understood it.
- **Two ideas look related** (one needs the other, or they touch the same thing): whether to combine them is a decision for step 4.
- **Anything that isn't an idea** (context, an aside): skip it, and say what you skipped.

Unrelated ideas stay separate all the way through: each becomes its own issue.

This step is done when every idea has a number and a one-line restatement, and every skipped part is noted.

## 2. Read the sources

Read these before writing any issue:

- **The templates** in `.github/ISSUE_TEMPLATE/`. Each one's frontmatter (the `---` block) gives its name and default labels; the rest is the body. **There are none:** stop and ask Skye how this project's issues should look, because an issue written with no template is a guess.
- **`SPEC.md`,** if it exists: the requirement IDs, and any out-of-scope lists (such as Later or Non-goals).
- **The project's CLAUDE.md:** its conventions for issues, labels and milestones.
- **The labels and milestones that exist:** `gh label list --json name,description` and `gh api 'repos/{owner}/{repo}/milestones?state=open' --jq '.[].title'`.
- **The open parents** (issues with children): `gh api --paginate 'repos/{owner}/{repo}/issues?state=open&per_page=100' --jq '.[] | select(.pull_request | not) | select(.sub_issues_summary.total > 0) | "#\(.number) \(.title)"'`. `--paginate` reads every page, and the `pull_request` filter drops PRs, which this endpoint also returns.
- **The code each idea touches:** one read-only Explore subagent per idea, all started in one message so they run in parallel, each on the `haiku` model. They only report which files are involved and how big the change looks, and `plan-issue` reads the code again before anything is built, so the cheapest model is enough.

This step is done when every source above is read or known to be missing, and every Explore subagent has reported.

## 3. Look for duplicates

For each idea, search **open and closed** issues:

```sh
gh issue list --state all --search "<a few key words>" --json number,title,state
gh issue view <N> --json title,body,state,comments
```

**An idea matches an existing issue:** say "matches #N (open/closed)", and suggest a comment in place of a new issue: on the open issue, adding what's new; or, if a closed issue's problem has come back, a new issue that links to it. Skye always decides this in step 4, because it changes whether an issue gets created. Her question quotes the comment you'd post, since her answer is the only approval it gets.

This step is done when every idea has been searched, and each match is noted with its suggested comment.

## 4. Grill

Follow `grilling` **high-impact only**, once, covering every idea, with two things always asked: a match from step 3, and an idea on SPEC.md's out-of-scope list. Send the first round with the restatements from step 1, and number each question by its idea (1.1 and 1.2 for idea 1, 2.1 for idea 2), so Skye can answer every idea in one reply.

These are the decisions to settle, where SPEC.md and the code don't already answer them:

- **Scope:** what's in and what's out. An idea on SPEC.md's out-of-scope list: quote the line, and ask whether to create it anyway, because that changes the scope.
- **Size:** one issue, or a parent with children (step 5).
- **Template:** which one fits.
- **Parent:** whether it belongs under an open parent from step 2.
- **Ships as,** for a new parent: `one PR` or `one PR per child`.
- **Combining** ideas that look related.
- **Milestone and labels:** recommend from those that exist. This skill never creates a label, so one that would help but doesn't exist is left off, and listed as an adopted choice so Skye hears of it.

This step is done when every decision is answered or adopted, for every idea.

## 5. Size each idea

One issue is one sitting, one branch, one PR.

- **Bigger work** becomes a parent, from the parent template, whose children are **vertical slices**: each a thin piece that works end to end on its own, so it can be built, tried and shipped alone.
- **Blocked-by links** go only where order matters: a child that needs another child's work first is blocked by it. Children that could be built in any order have none.
- **Independent ideas** get no links between them.
- **It fits an existing open parent:** make it a child of that parent, and write the line to add to the parent's Children list.

This step is done when every idea is one issue, a parent with children, or a child of an existing parent, and each blocked-by link has a reason.

## 6. Write

For each issue, write the following, without showing it in chat:

- **Title,** template, milestone and labels. The labels are the template's default labels plus any suggested ones, because `--body-file` skips the template's frontmatter, so its labels have to be passed by hand. Never a `stage:` label: a new issue has no stage until it's planned.
- **Parent and blocked-by,** if any.
- **Body:** every heading of the matching template, filled in, with its `<!-- … -->` guidance comments removed. Requirement IDs go where the template asks for them (such as a Delivers section). Acceptance criteria are checkboxes that someone can check by running the work or a test. Out of scope is a list.
- **A new parent's `**Ships as:**` line:** exactly `one PR` or `one PR per child`, as settled in step 4, because `/ship-issue` reads that line and stops on anything else.
- **A new parent's Children list:** each child as `#` and its title in brackets, in order (`1. # (Add the form)`), because the numbers come only when the children are created in step 7.
- **A child of an existing parent:** the line to add to that parent's Children list, written the same way.
- **A duplicate** Skye chose to comment on: the comment, as her answer left it, in place of a new issue.
- **A `## Decided without you` section,** last in every body: one line per choice adopted in step 4, with its reason, or "None". A parent lists the choices that span its children, and each child lists its own, so each is read where it applies.

This step is done when every issue has all of the above.

## 7. Create

Creating an issue can't be undone quietly: it's public at once, and can only be closed afterwards.

1. Write each body and each comment to its own file in the scratchpad directory.
2. Per idea, create the parent first, then each child in order:

   ```sh
   gh issue create --title "<title>" --body-file <file> --label <label> --milestone "<milestone>" --parent <P> --blocked-by <numbers>
   ```

   Leave out `--parent`, `--blocked-by` or `--milestone` when the issue has none. Each child's `--blocked-by` is the real numbers of the children that block it, which were created before it because of the order above.
3. Fill the real numbers into each parent's Children list, with `gh issue edit <P> --body-file <file>`:
   - **A new parent:** replace each `# (<title>)` with its child's number (`1. #23`).
   - **An existing parent:** re-read its body (`gh issue view <P> --json body`), add the line to the Children list as it is now, and write it back.
4. Post each comment with `gh issue comment <N> --body-file <file>`.
5. An existing issue that just became a parent loses its stage: `clear` it ([stages.md](../ship-issue/stages.md)).

**A command fails:** stop. Report what was created so far, with links, and what wasn't, and ask Skye how to carry on, rather than retrying, which could create an issue twice.

This step is done when every issue, Children-list edit and comment exists on GitHub, each new parent has no stage, and you have each link.

## 8. Hand back

Report each idea's one-line restatement next to the link of every issue created or comment posted for it, and anything Skye turned down. Don't wait for a reply before reporting: the restatement is how she spots a misread idea.

- **Skye asked to plan some of them** (such as "create and plan"): follow `plan-issue` for the issues she named.
- **Otherwise:** suggest planning them with `plan-issue`, naming the issues, and stop.

**Skye asks for a change** to a created issue, including overturning an adopted choice: make it straight away with `gh issue edit`, and update its `## Decided without you` section to match.

**The change needs issues created or closed** (splitting one into a parent and children, or combining two): an edit can't do it, so say which issues you'll create, edit and close, then do it. Keep each existing issue that can hold part of the new shape, create only what's missing as steps 6 and 7 describe, and close what's left over with `gh issue close <N> --reason "not planned"`. Then put the links right, on kept and closed issues alike: `gh issue edit <N>` with `--parent <P>` or `--remove-parent`, and `--add-blocked-by` or `--remove-blocked-by`, plus each parent's Children list, and `clear` the stage of an issue that became a parent ([stages.md](../ship-issue/stages.md)). The change is done when every issue you named has been created, edited or closed, its links and Children list match, and each `## Decided without you` section is current.

This step is done when Skye has every link, and either the issues she named are being planned or she has the suggestion to plan them.
