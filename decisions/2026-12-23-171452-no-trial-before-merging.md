# No trial before merging a skill change

Issue: #72

Skill changes merge without being tried by hand, in a throwaway or a real project. Problems found later become bug issues.

- **Why:** each throwaway trial means setting up a new GitHub repo, which costs more than it catches.
- **The accepted risk:** installed skills run from this folder, so a bug reaches every project as soon as `main` updates here.
- **A skill bug can close before anyone has seen the fix work.** If it still fails, that's a new issue.
- **It covers skill changes only.** A change to `install.sh` can still list steps to run, which need no new repo.
