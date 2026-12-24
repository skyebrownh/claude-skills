# A handover pushes and opens the PR

Issue: #65

Replaced in part by: [2026-12-23-214049-reviews-as-commit-statuses](2026-12-23-214049-reviews-as-commit-statuses.md): a child is pushed before it folds, each fold pushes the parent's branch, and the child's branch is deleted on GitHub too.

Skye typed `/ship-issue` after nearly every handover, so a passing handover now pushes the branch and opens or updates its PR, and she reviews on the PR.

- **The push steps are written once,** in `ship-issue/publishing.md`, which `/handover` and `/ship-issue` both follow. Making `/ship-issue` startable by Claude, for `/handover` to call, was left: it would run the checks twice, and it's written around her typing it as approval.
- **A narrow exception to "only Skye starts what pushes".** A skill Claude starts may push an issue branch and open or update its PR, because both are reviewed after. It never pushes the default branch, force-pushes or merges.
- **Draft while anything needs her.** The PR is a draft when the handover lists items under Needs you, so `/merge` stops on it. GitHub allows drafts on private repos on every plan since May 2025, going by secondary sources.
- **An updated PR's description is rewritten** from the latest handover, so it matches the branch. Hand edits are lost.
- **A "one PR" child folds only when nothing needs her,** because folding deletes its branch. Later fixes are ordinary commits on the parent's branch, handed over there, instead of a new child issue.
- **A parent's own handover replaces its children's** when deciding draft or ready. It reviews the whole branch, so an item fixed there would otherwise hold the PR in draft for good, through a child handover that's never replaced. The approved plan had any included issue's items make it a draft.
