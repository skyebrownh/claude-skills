# Check for reuse before writing, and stop dropping repeats

Issue: #59

Reviews flagged repeated code, then dropped it because each repeat was small, and the repeats added up. The check now happens where the code is written, and the review can't drop a repeat for being small.

- **`plan-issue` looks for something to reuse** before weighing approaches: the codebase first, then the standard library.
- **`tdd`'s refactor step checks for repeats,** including of code already in the repo, before it can be skipped.
- **`fresh-eyes` searches for existing code** the new code could have reused. Only the Standards reviewer does, because a repeat is a code smell and it already gets the smells list.
- **Two places is enough,** with no threshold for size.
- **A clear-cut repeat is a Fix:** merging it keeps behaviour the same and edits only files the change already touches. Calling an existing helper elsewhere counts. The limit matters because `handover` moves a Fix outside the plan to Needs you.
- **Any other repeat is listed under Dropped,** with why it isn't merged. That makes Dropped more than findings judged wrong.
- **A repeat is never Needs you,** because Needs you opens the PR as a draft, and repeats shouldn't hold up a PR. This holds even where a project's CLAUDE.md bans them.
- **`build` is unchanged, and `handover` changes only the wording of its Dropped template,** as both pick the behaviour up from `tdd` and `fresh-eyes`. A build without tests gets no check while building, though the review still sees its repeats.

## Borrowed from ponytail

The two questions, in order, come from **DietrichGebert's ponytail** ([SKILL.md](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md), MIT), where they are steps in a longer list headed "The smallest complete change".

Left out: installing the plugin, the list's other steps, the `shortcut:` comments its debt ledger collects, the closing line saying what was skipped, and its audit, debt and gain commands.
