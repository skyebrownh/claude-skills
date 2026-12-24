# Process migrations

Each project records which version of Skye's process it was set up for, under **Process version** in its `.claude/workflow.md`. When this repo changes something that projects set up earlier also need (a renamed heading in `workflow.md`, a line in an issue template), the change gets a new version here, with the steps that bring a project from the version before it.

- **The current version** is the newest heading below. `/setup-project` writes it into new projects, and `/ship-issue` and `/merge` compare a project's version with it.
- **A project with no Process version section** is on version 1.
- **A project is behind** when its version is lower than the current one. It needs every migration above its version, applied in order.

## How to apply a migration

Each change names a file, the text it expects to find there, and what to do. Apply it only if the expected text is there **exactly**. If it isn't, the project has probably been customised, so stop and ask Skye what to do rather than overwriting her change. A migration can say to treat a missing text differently. A change marked "if the file exists" is skipped, with a note, when the project doesn't have that file.

`/setup-project` shows every pending change together, applies them only after Skye approves, and sets **Process version** last, so a project that stops partway still reads as behind.

New migrations go at the bottom, numbered one higher than the last.

## 1: Starting point

The process as it stood before versions existed (before #14). There's nothing to change.

## 2: Parent PRs

**Why:** `/ship` and `/merge` now ship a parent issue's children together as a "parent PR" (#3), and projects record their process version (#14).

**Changes:**

1. **`.claude/workflow.md`**, under `## Merging`: replace `- Multi-issue PR:` with `- Parent PR:`, keeping the rest of the line.
2. **`.github/ISSUE_TEMPLATE/parent.md`**, if the file exists and has no `**Ships as:**` line: under `## Directive`, after its comment, add a blank line and then:

   ```markdown
   **Ships as:** <!-- one PR / one PR per child -->
   ```

   Then tell Skye that any **open** parent issue also needs a `**Ships as:**` line before `/ship` will run on its branch. `/setup-project` doesn't edit issues.
3. **`.claude/workflow.md`**: add the `## Process version` section from [workflow-template.md](workflow-template.md) directly above `## Default branch`, holding `2`.

## 3: Commit during the build

**Why:** Claude now commits on the issue's branch during the build, `/handover` records each handover as a comment on the issue, and `/ship` pushes committed, handed-over branches, folding a "one PR" parent's children into its branch (#18).

**Changes:**

1. **`CLAUDE.md`**, if the file exists: rewrite each of these lines, matching the whole line exactly.
   - Expected:

     ```markdown
     - Leave changes uncommitted until I've reviewed them in my editor. When the work is ready, suggest a commit message and wait for my OK (in chat, or by running `/ship` or `/ship-set`) before committing.
     ```

     Becomes:

     ```markdown
     - Claude commits on the issue's branch during the build and never pushes before `/ship`. I review the committed branch from its handover.
     ```

   - Expected:

     ```markdown
     - Committing (I review uncommitted changes first)
     ```

     Becomes:

     ```markdown
     - Pushing any branch, or committing on `main`
     ```

   - Expected:

     ```markdown
     Running `/ship` or `/ship-set` is my approval to commit, and `/merge <PR#>` is my approval to merge (#69). Saying it in chat still works. These skills only start when I type them.
     ```

     Becomes:

     ```markdown
     Running `/ship` is my approval to push and open the PR, and `/merge <PR#>` is my approval to merge (#69). Saying it in chat still works. These skills only start when I type them.
     ```

   Then list, with line numbers, every other line of CLAUDE.md that mentions `/ship-set`, "multi-issue", "uncommitted" or a suggested commit message, and tell Skye they describe the old process and need editing by hand. Don't rewrite them: each one is worded for its project.
2. **`.claude/workflow.md`**, if it has no `## Manual test setup` section: add that section from [workflow-template.md](workflow-template.md) directly after the `## Checks before committing` section (after its closing code fence), and ask Skye what goes in it, as step 4 of `/setup-project` would. Remove the section if she says there's nothing to set up.
3. **`.claude/skills/ship-set/`**, if it exists: tell Skye that `/ship <child#>` now folds a child into its parent's branch, which replaces it, and suggest removing the folder. Don't delete it.
4. **`.claude/workflow.md`**: set **Process version** to `3`.

## 4: `/ship` is now `/ship-issue`

**Why:** Claude Code's built-in `ship` skill stopped this one from loading, so it was renamed to `ship-issue` (#69).

**Changes:** changes 1 to 4 swap `/ship` for `/ship-issue` in lines an earlier setup wrote. Projects were set up at different times, so here a missing wording doesn't stop the migration: swap whichever is there, and change 5 reports what's left. When migration 3 is pending too, look for these in the text as migration 3 leaves it, including the lines it adds.

1. **`.claude/workflow.md`**, the comment at the top, either wording:
   - `personal skills (/handover, /ship, /merge) read,`
   - `personal skills (/ship, /merge) read,`
2. **`.claude/workflow.md`**, the comment under `## Checks before committing`, either wording:
   - `and again when /ship runs.`
   - `Every command must pass before /ship commits.`
3. **`.github/ISSUE_TEMPLATE/parent.md`**, if the file exists: `/ship reads the "Ships as" line.`
4. **`CLAUDE.md`**, if the file exists:
   - ``never pushes before `/ship`.``
   - ``Running `/ship` is my approval to push and open the PR``
   - the pointer to `workflow.md`: ``(`/handover`, `/ship`, `/merge`)`` or ``(`/ship`, `/merge`)``
5. **Every file above that exists:** after those swaps, list, with file and line number, each line that still mentions `/ship` as a command (`/ship-set` and `/ship-local` are different ones), and tell Skye to edit them by hand. Don't rewrite them: each one is worded for its project.
6. **`.claude/workflow.md`**: set **Process version** to `4`.

## 5: A handover pushes and opens the PR

**Why:** a passing `/handover` now pushes the issue's branch and opens or updates its PR, so nothing waits for `/ship-issue` (#65). A project's CLAUDE.md that says otherwise would contradict the skills.

**Changes:** these lines are only in projects that had them rewritten by an earlier migration, or worded them the same way, so a missing one doesn't stop the migration. Change whichever is there, matching the whole line, and change 2 reports what's left. When migrations 3 or 4 are pending too, look for the lines as those leave them.

1. **`CLAUDE.md`**, if the file exists:
   - Expected:

     ```markdown
     - Claude commits on the issue's branch during the build and never pushes before `/ship-issue`. I review the committed branch from its handover.
     ```

     Becomes:

     ```markdown
     - Claude commits on the issue's branch during the build. A passing handover pushes the branch and opens its PR, where I review it.
     ```

   - Expected:

     ```markdown
     - Pushing any branch, or committing on `main`
     ```

     Becomes:

     ```markdown
     - Pushing anything but an issue's branch from its handover, or committing on `main`
     ```

   - Expected:

     ```markdown
     Running `/ship-issue` is my approval to push and open the PR, and `/merge <PR#>` is my approval to merge (#69). Saying it in chat still works. These skills only start when I type them.
     ```

     Becomes:

     ```markdown
     A handover pushes an issue's branch and opens its PR without asking. Running `/ship-issue` retries it, and `/merge <PR#>` is my approval to merge (#69). Saying it in chat still works. `/ship-issue` and `/merge` only start when I type them.
     ```

2. **`CLAUDE.md`**, if the file exists: after those changes, list, with line numbers, every other line that says pushing waits for Skye or for `/ship-issue`, and tell her to edit them by hand. Don't rewrite them: each one is worded for its project.
3. **`.claude/workflow.md`**: set **Process version** to `5`.

## 6: A failed push is retried with `/handover`

**Why:** since reviews became commit statuses (#76), a failed push is retried with `/handover`, because `/ship-issue` reviews nothing. A fold also pushes and deletes branches. The sentence migration 5 wrote is wrong on both.

**Changes:** only projects where migration 5 wrote this sentence, or that worded it the same way, have it, so a missing one doesn't stop the migration. When migration 5 is pending too, look for the sentence as 5 leaves it.

1. **`CLAUDE.md`**, if the file exists:
   - Expected:

     ```markdown
     A handover pushes an issue's branch and opens its PR without asking. Running `/ship-issue` retries it, and `/merge <PR#>` is my approval to merge (#69). Saying it in chat still works. `/ship-issue` and `/merge` only start when I type them.
     ```

     Becomes:

     ```markdown
     A handover pushes an issue's branch and opens its PR without asking. Folding a child into its parent also pushes the parent's branch and deletes the child's, here and on GitHub, without asking. Running `/handover` again retries a failed push, and `/merge <PR#>` is my approval to merge (#69). Saying it in chat still works. `/ship-issue` and `/merge` only start when I type them.
     ```

2. **`CLAUDE.md`**, if the file exists: after that change, list, with line numbers, every other line that says `/ship-issue` retries a failed push, and tell her to edit them by hand. Don't rewrite them: each one is worded for its project.
3. **`.claude/workflow.md`**: set **Process version** to `6`.

## 7: Issues have stage labels

**Why:** skills read where an issue stands from its `stage:` label (#77), so a project needs the labels, and its open issues need labelling.

**Changes:**

1. **GitHub**, not a file: follow [stage-labels.md](stage-labels.md), which creates the labels and labels the open issues. Show its list with the other pending changes.
2. **`.claude/workflow.md`**: set **Process version** to `7`.
