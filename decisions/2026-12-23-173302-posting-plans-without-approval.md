# Posting plans without a chat approval

Issue: #64

`/plan-issue` asks only the high-impact questions, posts the finished plan as `## Plan`, and typing `/build <N>` approves it. Reading each draft in the chat and approving it was one more wait before a build that Skye was going to start by hand anyway.

- **Claude may still start `/plan-issue`,** though it now posts a plan, and can edit an issue, unprompted. Both are records Skye reads afterwards, nothing is built until she types `/build`, and `/draft-issue` needs to hand over to it.
- **Questions come before the post,** rather than sitting open inside a posted plan. It's one more stop, but `/build` can then treat any posted plan as finished.
- **Comments after the plan stop `/build`,** which shows them and asks whether to replan or build as is, because the plan may not include them.
- **Only Skye's comments count,** as corrections, plans or handovers, because anyone can comment on a public repo. Claude posts plans and handovers under her account, so those are told apart from her corrections by their heading.
- **Criterion edits she asked for, and rewordings, are made without asking.** Adding, dropping or altering one on Claude's own judgement is asked, because it changes what gets built.
- **Older `## Plan (approved)` comments still count,** so no issue needs replanning and no project needs a migration.
- **Plans are found by each comment's first line.** GitHub search ignores `#` and parentheses, so it can't tell `## Plan` from any comment that mentions a plan.
