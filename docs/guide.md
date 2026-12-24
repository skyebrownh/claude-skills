# User guide

How to work with these skills: which to use, in what order, and what each does. Each skill gets one line here. Its `SKILL.md` has the exact steps, and its page in `docs/skills/` has the finer points.

```mermaid
flowchart LR
    draft["/draft-issue"] --> plan["/plan-issue N"]
    plan --> build["/build N"]
    build --> handover["/handover"]
    handover --> review{"You review the PR"}
    review -- "revisions" --> build
    review -- "approved" --> merge["/merge PR"]
```

Commands you type are approvals: only you start `/new-project`, `/draft-issue`, `/build`, `/ship-issue` and `/merge`. The rest Claude may also start when they fit.

## Set up

Once per machine, run `./install.sh` (see the [README](../README.md#install)). Then, once per project:

- [`/new-project <idea>`](skills/new-project.md): for a brand-new project. Turns an idea into a spec, CLAUDE.md, README, GitHub repo and first commit, one approved phase at a time.
- [`/setup-project`](skills/setup-project.md): for an existing project. Interviews you and writes `.claude/workflow.md`, the project facts (checks, merge style, whether merging deploys) the later skills read. Run it again when a skill says the project is behind.

## Each issue

Every change starts from an issue, so it has a recorded reason. Claude waits for you between steps, except that `/build` runs `/handover` itself, which pushes the branch and opens its PR.

1. [`/draft-issue <idea>`](skills/draft-issue.md): turns ideas into issues from the project's templates, splitting bigger work into a parent with children. Asks only the high-impact questions, then creates them.
2. [`/plan-issue <N>`](skills/plan-issue.md): asks only the high-impact questions, then posts the plan on the issue as `## Plan`, listing what was decided for you.
3. [`/build <N>`](skills/build.md): approves the latest plan, makes the issue's branch and builds it, committing as it goes. Each handover pushes its branch and opens the PR. Several issues build in parallel, each told where the others share a file.
4. [`/handover`](skills/handover.md): runs the checks and a review, then posts a `## Handover` comment: what changed, test results, the review's findings and manual test steps. `/build` runs it for you.
5. **You review** the PR and the handover. For changes, ask for them: they become new commits and a new handover, made in this folder even on another branch.
6. [`/ship-issue <N>`](skills/ship-issue.md): only when needed. Opens a PR that didn't open, or ships a reviewed branch by hand: it pushes and opens or updates the PR. With several branches, it warns which pairs will conflict once the first merges. A parent's `Ships as:` line decides whether its children ship as one PR or one each.
7. [`/merge <PR#>`](skills/merge.md): merges the PR, cleans up the branch, closes a finished parent, and lists what to check after a deploy. It also fixes any other open PR the merge left conflicting, on that PR's branch, and pushes the fix for you to review there.

## Where each issue stands

Each open issue has one label that the skills set, so GitHub's issue list shows what's waiting on what. A parent has none.

| Label | What's next |
| --- | --- |
| none | `/plan-issue <N>` |
| `stage:planned` | `/build <N>` |
| `stage:building` | it's being built. If the build stopped, `/build <N>` resumes it |
| `stage:needs-you` | decide the handover's Needs you items |
| `stage:in-review` | review the PR, then `/merge <PR#>`. A child folded into its parent waits for the parent's PR |

## Along the way

Claude starts these itself when the work calls for them, mostly from inside the skills above. You can also ask for them by name.

- [`grilling`](skills/grilling.md): rounds of numbered questions, each with a recommended answer, until every decision is settled. `/draft-issue` and `/plan-issue` have it ask only the high-impact ones. Used by `/new-project`, `/setup-project`, `/draft-issue` and `/plan-issue`.
- [`tdd`](skills/tdd.md): builds test-first in thin red-green slices, testing behaviour from the plan and checking for repeated code. Used by `/build`, and for bug fixes.
- [`fresh-eyes`](skills/fresh-eyes.md): a review by readers with fresh context, which only reports. Used by `/handover` on a branch, and by `/new-project` on the spec.
- [`writing-skills`](skills/writing-skills.md): the style guide for skills and CLAUDE.md files. Used whenever one is written or changed.

## Housekeeping

- **Switch this repo back to `main`** (`git switch main`) when you're done with a branch here. Installed skills are links into this folder, so whatever branch is checked out is the version every project runs.
