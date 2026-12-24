# `/ship-issue`

Pushes the committed, handed-over branch for one or more issues and opens each one's pull request. For a child whose parent ships as one PR, it folds the child's branch into the parent's branch instead. It never merges.

For the exact steps, see its [SKILL.md](../../skills/workflow/ship-issue/SKILL.md), with [finding-the-parent.md](../../skills/workflow/ship-issue/finding-the-parent.md), [publishing.md](../../skills/workflow/ship-issue/publishing.md) for the push and pull request steps (which `/handover` follows too), and [parent-pr.md](../../skills/workflow/ship-issue/parent-pr.md) for parents and children.

## When to use it

Rarely: a passing `/handover` already pushes the branch and opens its PR. Type `/ship-issue` to open a PR that didn't open, to fold a child that still has items under Needs you, or to ship a reviewed branch by hand. A push that failed is retried with `/handover`. Only you start it: typing it is your approval to push.

- **`/ship-issue`** ships the current branch's issue.
- **`/ship-issue 12 13`** ships those issues, in that order.

## What you'll see

1. It checks every issue before shipping any: nothing uncommitted, each issue open and not blocked, and a local `<N>-*` branch for each issue that isn't a parent.
2. It checks that each branch tip has a passing `handover` commit status, and reads the issue's latest `## Handover` comment posted by you, for the PR description (others are ignored, because anyone can comment on a public repo).
3. With several branches, it dry-runs a merge of each pair and notes which ones will conflict. That changes nothing, and doesn't stop the ship.
4. It re-runs the project's checks on each branch, then switches back to the branch you were on.
5. It pushes each branch and opens its PR, or updates the open one, filled in from the project's PR template, the latest handover and the issue's acceptance criteria. The PR is a draft while the handover lists anything under Needs you.
6. It reports each PR's link and whether GitHub says it can merge, names the pairs that will conflict, and says what merging will do (including whether it deploys). Then it stops.

A fold labels the child `stage:in-review`. Stage labels aren't copied to PRs.

### Parents and children

Bigger work is a **parent** issue with **children**. The parent holds no work of its own; its `**Ships as:**` line says how the children become PRs, and `/ship-issue` reads it every time.

**`one PR per child`:** each child is a thin slice that works on its own, with its own branch and PR. `/ship-issue <child>` ships it like a single issue, and the PR also says `Part of #P`. `/ship-issue <parent>` stops, because there's nothing to ship there.

**`one PR`:** all the children end up in one PR, on the parent's branch.

1. **Each child is folded.** It was built on its own branch, cut from the parent's branch. Folding squashes that branch into **one commit** on the parent's branch, titled with the child's title, however many commits the build made, then pushes the parent's branch and deletes the child's, here and on GitHub. It needs a passing status on both branches first. Its handover does this once nothing needs you; `/ship-issue <child>` does it even with items open.
2. **The last fold opens the PR.** It opens one PR that closes the parent and every child, with a section per child. It's a draft while something is under Needs you: in the children's latest handovers, or, once the parent has a handover of its own, in that one and in any child folded after it.
3. **Later fixes are commits on the parent's branch,** handed over from there. The handover is posted on the parent, and updates the PR.

How it knows a child is folded: it looks for a commit on the parent's branch whose subject is the child's title. The child's own state can't tell it, because the child stays open until the parent's PR merges.

**A fold that conflicts** (a sibling folded earlier changed the same lines) is resolved by Claude, keeping both sides where it can. The fold commit's message records each choice, and you review it in the parent PR. The checks run on every fold before it's committed. If they fail and the fix isn't part of resolving a conflict, it undoes the fold and stops.

## Decisions it asks you about

- **No issue number on a branch without one** (or on the default branch): which issue to ship.
- **More than one local `<N>-*` branch:** which one.
- **A closed child** when opening a parent's PR: whether to leave it out.

It never decides how a parent ships. With no `Ships as:` line, or one it doesn't recognise, it stops and asks you to set it on the parent.

## Gotchas

- **A tip with no passing status, or no handover comment:** it stops and offers to run `/handover`. Review the new one, then run `/ship-issue` again.
- **A folded child can't be re-shipped.** Its branch is gone and its work is the fold commit. Fix it on the parent's branch.
- **A parent with unfolded children** stops, and names each child that isn't folded.
- **A blocker is ignored** only when it's a sibling under the same "one PR" parent that's already folded, or earlier in the same `/ship-issue`. Any other open blocker stops it.
- **A pair that will conflict** can still ship. Once the first merges, `/merge` fixes the second on its branch.
- **`mergeable` reads `UNKNOWN`** for a few seconds after a PR opens. That's GitHub recalculating, not a problem.

## Why it works this way

- **A commit status is the proof of review,** so `/ship-issue` works from any session and a commit added after review stops it: [reviews as commit statuses](../../decisions/2026-12-23-214049-reviews-as-commit-statuses.md). Squash-folding children was first settled in [shipping committed branches](../../decisions/2026-10-16-001711-shipping-committed-branches.md). Its rule that a fold conflict waits for you was later replaced by [fixing conflicts on the branch](../../decisions/2026-10-18-232724-fixing-conflicts-on-the-branch.md).
- **`Ships as:` is your call,** and with no line it stops rather than guess: [parent and child issues](../../decisions/2026-10-15-172511-parent-and-child-issues.md).
- **A handover does the same pushing,** so you review on the PR: [handover opens the PR](../../decisions/2026-12-23-163306-handover-opens-the-pr.md).
- **It warns about conflicting pairs,** because the fix comes after the first merge anyway: [fixing conflicts on the branch](../../decisions/2026-10-18-232724-fixing-conflicts-on-the-branch.md).
