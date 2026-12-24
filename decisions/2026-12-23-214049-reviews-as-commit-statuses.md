# Reviews are recorded as commit statuses

Issue: #76

Skills worked out whether a commit had been reviewed by finding a `## Handover` comment and reading its Covers line. That was fragile, so a reviewed commit now carries a `handover` commit status, and the comment is read only for what it says.

- **Publishing records it,** after the push, because GitHub only takes a status for a commit it has. So a child of a "one PR" parent is now pushed too.
- **Passing means reviewed,** even with items under Needs you: the draft PR already holds those back.
- **A first push needs no status,** because pushing merges and deploys nothing. Folding, opening a PR and merging need one.
- **The tip vouches for the branch.** A fold runs only when the child's tip and the parent's tip have passed, then pushes the parent and records a status on the fold commit. Checking every commit was left: a build's intermediate commits never get a status.
- **A fold deletes the child's branch on GitHub,** an exception to asking before deleting a remote branch, because the work is then on the parent's branch.
- **A failed push is retried with `/handover`,** because `/ship-issue` reviews nothing and so records nothing.
- **The commands are in one Markdown file,** `ship-issue/review-status.md`. A tested script is left to #77.
