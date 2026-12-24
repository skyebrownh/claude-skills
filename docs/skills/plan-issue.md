# `/plan-issue`

Turns an issue into a finished plan and posts it on the issue as `## Plan`, where `/build` reads it. Typing `/build <N>` approves it.

For the exact steps, see its [SKILL.md](../../skills/workflow/plan-issue/SKILL.md).

## When to use it

- After an issue is created, before building it. Type `/plan-issue <N>`, or several numbers to plan a few at once.
- Claude may also start it, for example when you ask `/draft-issue` to "create and plan". It only posts a plan, and edits an issue within the limits below, so you review both afterwards.
- It works without `workflow.md`. The plan then says the checks will come from `/setup-project`.

## What you'll see

1. It checks each issue is open and not a parent, and names any open issue blocking it.
2. It reads the issue and your comments on it, its parent, the spec, CLAUDE.md and the code the work affects.
3. It checks whether the codebase, then the standard library, already covers what's needed, and names what will be reused. For work with more than one reasonable way to do it, it weighs two approaches and picks one. Simple work gets one line on why one approach is enough.
4. It asks you only the high-impact questions, and takes its own recommendation on the rest.
5. It posts the plan on the issue without writing it out in the chat. You see the link, anything that needs you, and `/build <N>`. The issue is labelled `stage:planned`, even on a replan of one that was further along.

The plan's sections are set out in step 5 of its [SKILL.md](../../skills/workflow/plan-issue/SKILL.md): mainly the decisions made, the files that change and why, and how it will be tested.

### Replanning

If an issue already has a plan, it asks before replanning, and names the comments you've made since. A new plan is a new comment, and the latest one counts. Older plans headed `## Plan (approved)` still count.

## Decisions it asks you about

- **High-impact questions only:** architectural or hard to undo, nothing to base an answer on, a big change to scope or size, or a new dependency, money, security or data loss. Every other choice is listed in the plan under **Decided without you**.
- **Criterion edits it wants to make itself:** adding, dropping or altering one changes what gets built, so it asks. An edit you asked for in a comment, or a rewording that keeps the meaning, is made without asking. The plan lists both.

## Gotchas

- **Parents aren't planned.** A parent holds no work of its own, so it stops and says to plan its children.
- **A blocked issue can still be planned.** `/build` is what waits for the blocker.
- **The plan names no branch.** `/build` makes it when the build starts.
- **A prototype is recommended, not built.** If a decision needs one, the plan says what it would answer, and building it is separate work.
- **Read the plan before `/build`.** Typing it is your approval, and the plan is only on the issue.
- **Only your comments count** as corrections, and only your plan comments count as plans. Other people's are ignored, because anyone can comment on a public repo.

## Why it works this way

- [Why the plan is posted without a chat approval, and why Claude may still start it](../../decisions/2026-12-23-173302-posting-plans-without-approval.md).
- [Why it looks for something to reuse first](../../decisions/2026-12-24-103659-reuse-before-writing.md).
- [Why it runs without `workflow.md`](../../decisions/2026-10-16-014625-planning-issues.md).
- [How parent and child issues work](../../decisions/2026-10-15-172511-parent-and-child-issues.md).
- [Why its code reading runs on a cheaper model](../../decisions/2026-10-19-154955-cheaper-lookup-subagents.md).
