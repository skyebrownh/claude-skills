# `/handover`

Hands the committed work on an issue's branch over for your review. It runs the project's checks and a `fresh-eyes` review, posts a `## Handover` comment on the issue that names the exact commit it covers, then pushes the branch, records a `handover` commit status on the reviewed commit and opens or updates its pull request, so you review there.

For the exact steps, see its [SKILL.md](../../skills/workflow/handover/SKILL.md).

## When to use it

- **At the end of `/build`,** which runs it for you.
- **After a round of revisions,** once the new commits are on the branch.
- **Whenever you ask for a handover** of the branch that's checked out.

Claude may start it itself, because the comment and the pull request are both reviewed after they're posted. It pushes without asking: only the issue's branch, never the default branch, and it never force-pushes or merges.

## What you'll see

1. It checks the branch: not the default branch, named `<N>-<slug>`, its issue open, nothing uncommitted, and at least one commit of its own.
2. It runs every check from `.claude/workflow.md`. If one fails, it stops and posts nothing, because a handover says the work is ready.
3. It runs `fresh-eyes`, and fixes in-plan findings, one commit each.
4. It posts the handover on the issue without asking, and doesn't show the text in chat. Chat gets a short hand-back: the comment's link, the checks result, how many items are under **Needs you**, and anything missing from `.claude/workflow.md`. You review the comment after it's posted.
5. It publishes the branch: pushes it, records the commit status and opens the PR, or updates the open one, rewriting its description from this handover. The PR is a **draft** (GitHub won't merge it) while anything is under Needs you, and ready otherwise. A child of a "one PR" parent is pushed, then folded into the parent's branch once nothing needs you. Each fold pushes the parent's branch and deletes the child's, here and on GitHub, and the last one opens the parent's PR.

Failing checks push nothing. Neither does an open blocker, two branches for one issue, or a branch on GitHub with commits yours lacks: the comment is still posted, but no status is recorded, and you're told why. Running `/handover` again retries. Once the status is recorded, the issue is labelled `stage:needs-you` or `stage:in-review`, so a failed push leaves it `stage:building`. If you accept a draft's open items without new commits, click **Ready for review** on GitHub or ask Claude to.

The handover has a fixed shape: **Branch**, **Covers** (the commit), **Compared with** (the base), what changed (a line per file), test results, the review's findings, and manual test steps.

### The review's findings

`fresh-eyes` reports Fix, Needs you and Dropped. The handover regroups them, fixing the Fix findings inside the plan and moving the rest to Needs you:

- **Needs you** comes first, because it's what you act on. Each has a ➡️ **Recommend** line.
- **Fixed:** in-plan findings Claude fixed, each as its own commit, with a ✅ line saying how and why, and the commit's short id. A separate commit lets you revert one fix on its own.
- **Dropped:** findings Claude judged wrong, and repeats it isn't merging, each with why, so you can overrule the judgement.

A finding that needs new behaviour, outside the plan, isn't fixed. It goes under Needs you, recommending a new issue, so the plan you approved stays the plan that was built and the idea isn't lost.

## Gotchas

- **A later commit hasn't been reviewed.** It has no status, so folding, `/ship-issue` and `/merge` stop until you run `/handover` again.
- **Run it again rather than editing a comment.** The latest `## Handover` you posted on the issue is the one that counts, and anyone else's is ignored.
- **Files are plain paths, not links.** The comment is posted before anything is pushed, so a GitHub link could be broken.
- **Hand edits to a PR description are lost** at the next handover, which rewrites it.
- **No Manual test setup in `workflow.md`:** it carries on, and says that `/setup-project` adds the section.

## Why it works this way

- **A commit status marks what was reviewed,** so any session can tell whether the branch has moved since, without reading comments for it: [reviews as commit statuses](../../decisions/2026-12-23-214049-reviews-as-commit-statuses.md).
- **Needs you, Fixed and Dropped,** with each answer on its own line and an emoji to find it by: [clearer reports](../../decisions/2026-10-16-194758-clearer-reports.md).
- **The handover is on the issue only,** because the comment is the record the PR description is written from and a copy in chat is noise: [handover on the issue only](../../decisions/2026-10-22-205439-handover-on-the-issue-only.md).
