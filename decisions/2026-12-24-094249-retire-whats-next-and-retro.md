# Retiring `/whats-next` and `/retro`

Issue: #81

Both skills are deleted because Skye wasn't using them, and she wants the skills kept lean and matched to what she does use. They're retired for now rather than judged wrong, so they can come back.

- **The last commit on `main` that had them is `42a53d1`.** To restore both, with their docs pages:

  ```sh
  git checkout 42a53d1 -- skills/workflow/whats-next skills/authoring/retro docs/skills/whats-next.md docs/skills/retro.md
  ```

  Then run `./install.sh`. That brings back the skills, not the mentions of them: the PR that closed #81 removed those from `README.md`, `docs/guide.md`, both `CLAUDE.md` files and three shared workflow files, so its diff shows what to put back. The other skills may have changed since, so read the restored steps against them before using them.
- **Deleted rather than moved to `skills/in-progress/`.** That folder is for drafts, and a parked copy would drift as the other skills change.
- **The global "suggest `/retro`" rule went with it,** with nothing in its place.
- **An issue's stage is still worked out, not stored.** Stage labels were considered and dropped as part of [`/whats-next`](2026-10-17-012844-whats-next.md), and that still describes the workflow. #77 plans to change it.
