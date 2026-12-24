# `/draft-issue`

Turns one idea, or several, into GitHub issues from the project's own templates, asking you only the high-impact questions and creating the issues without a draft to approve.

For the exact steps, see its [SKILL.md](../../skills/workflow/draft-issue/SKILL.md).

## When to use it

- Whenever you want to change something in a project, since every change starts from an issue.
- Only you start it. Typing `/draft-issue <ideas>` approves creating the issues.
- You can pass several ideas at once, such as a list of feedback, or the line `/new-project` hands you.
- It works before `/setup-project` has run: it finds the templates, labels and `SPEC.md` by looking.

## What you'll see

1. It numbers each idea and restates it in one line, so you can see how it understood you. Anything that isn't an idea is skipped, and it says what.
2. It reads the issue templates, `SPEC.md`, CLAUDE.md, the labels and milestones, the open parents, and the code each idea touches.
3. It searches open and closed issues for duplicates.
4. It asks the high-impact questions once for all the ideas, numbered by idea (1.1, 2.1), so you can answer everything in one reply. If there are none, it goes straight on.
5. It creates the issues, without showing drafts.
6. It reports each idea, restated in one line, next to its links. Ask for any change and it edits the issue straight away. Where an edit isn't enough, as when splitting or combining issues, it says which it will create, edit and close, then does it.

Each issue ends with a **Decided without you** section: every choice it made for you, with the reason, or "None".

When it's done, it suggests planning the new issues with `/plan-issue`. If you asked it to "create and plan", it moves straight on to planning.

## Decisions it asks you about

It asks when a choice is architectural or hard to undo, has no basis in the spec, code or conventions, changes scope or size a lot, or involves a new dependency, money, security or data loss. So an idea on the spec's out-of-scope list is always a question.

**A duplicate** is also always asked about. When an idea matches an open issue, it suggests a comment on that issue in place of a new one, and quotes the comment it would post. When a closed issue's problem has come back, it suggests a new issue that links to the old one.

Everything else it usually decides for you and records in the issue:

- **Size:** one issue, or a parent with children. One issue is one sitting, one branch, one PR. Bigger work becomes a parent whose children are vertical slices: thin pieces that each work end to end on their own.
- **Template, milestone and labels,** from the ones that exist.
- **Parent:** whether an idea belongs under an open parent.
- **Ships as,** for a new parent: `one PR` for all its children, or `one PR per child`.
- **Combining ideas** that look related.

## Gotchas

- **Read "Decided without you".** Nothing waits for you to check it, so that section is where a wrong choice shows up.
- **Issues are public as soon as they exist.** A change afterwards edits the issue, but watchers may already have been notified.
- **New issues get no `stage:` label,** which means they need a plan. An issue that becomes a parent loses its stage.
- **It never creates a label.** A new label changes the repo for every issue after it, so a missing one is left off, and listed under Decided without you.
- **If a create fails,** it stops and reports what was created so far, rather than retrying. A retry could create the same issue twice.
- **No issue templates in the project:** it stops and asks how issues should look, rather than guessing.
- **Blocked-by links** go only where one child really needs another first.

## Why it works this way

- [Why only you start it, and why it never creates labels](../../decisions/2026-10-16-014310-drafting-issues.md).
- [Why it decides minor choices and skips the draft approval](../../decisions/2026-12-22-191559-deciding-minor-choices.md).
- [How parents, children and Ships as work](../../decisions/2026-10-15-172511-parent-and-child-issues.md).
- [Why its code lookups run on a cheaper model](../../decisions/2026-10-19-154955-cheaper-lookup-subagents.md).
