# Ship a parent that ships as one PR

[publishing.md](publishing.md) sends you here for a parent #P whose **Ships as** is `one PR`. Its children are built on their own branches, cut from #P's branch. Each child is **folded** into #P's branch as one commit, by its handover once nothing needs Skye, or by `/ship-issue <C>`. Each fold pushes #P's branch, and once every child is folded, one PR closes #P and every child. Put each step below on the task list.

Find #P's branch, and whether a child is folded, with [finding-the-parent.md](finding-the-parent.md).

## Fold a child

#C isn't folded yet: step 4 of [finding-the-parent.md](finding-the-parent.md) says how to tell.

**Check both branches first,** after `git fetch origin`. A fold vouches for everything on #P's branch, so everything going into it must be reviewed ([review-status.md](review-status.md)):

- **#C's tip** must have passed. If it hasn't, stop, and offer `handover` on #C's branch.
- **#P's tip** must have passed too, unless `git log --oneline origin/<default branch>..<P's branch>` prints nothing, because the branch has no work of its own yet. If it hasn't passed, stop, and offer `handover` on #P's branch.
- **GitHub's copy of either branch has commits the local one lacks:** stop ([publishing.md](publishing.md) step 1 has the commands).

**Choose the folder to fold in.** Run `git worktree list`:

- **A folder already has #P's branch checked out:** fold there, running each command with `git -C <its path>`. It has to be clean (`git -C <its path> status --porcelain` prints nothing): if it isn't, stop and ask Skye what the changes are.
- **None does:** switch the folder you're in to it. In a parallel build you're in #C's worktree, so Skye's folder never changes branch.

```sh
git switch <P's branch>
git merge --squash <C's branch>
```

`--squash` stages every change on #C's branch as one set, without committing, so the parent's branch gets one commit per child however many commits the child's build made.

**It reports a conflict:** a sibling folded since #C's branch was cut changed the same lines. Resolve each conflicted file, keeping both sides where both are wanted. Where they can't both stay, pick the one that fits both children's plans ([finding-the-plan.md](../plan-issue/finding-the-plan.md)) best, and note why. `git add` each file by name. The commit body below records each resolution, and Skye reviews it in the parent PR, so there's no stop for her OK.

Run every command under **Checks before committing** on the staged result, before committing. #C's own checks ran on its branch alone, and the parent's branch may hold siblings folded since #C's branch was cut, and a merge can combine cleanly yet still break. **A check fails:** fix it if the fix is part of resolving the conflict. **It can't be fixed that way:** undo the fold, so nothing is left uncommitted, then switch back, stop, and report what failed:

```sh
git reset --merge
git switch <the branch you started on>   # only if you switched
```

`git reset --merge` puts the parent's branch back as it was. (`git merge --abort` doesn't work here: a squash merge leaves no merge in progress for it to abort.)

Commit:

```sh
git commit -F - <<'EOF'
<C's title>

Part of #<P>

<only after a conflict: each conflicted file, and what was kept and why>

Co-Authored-By: <the co-author line>
EOF
```

Then push #P's branch, and record the status on the fold commit, which has passed the checks and holds only reviewed work. A resolved conflict is reviewed in the parent PR.

```sh
git push -u origin <P's branch>
```

Record it as [review-status.md](review-status.md) says. **The push or the record fails:** keep #C's branch, here and on GitHub, report why, and stop. Running `handover` on #P's branch retries, and removes #C's branch once the parent's PR opens.

Then release #C's branch and delete it, on GitHub first:


```sh
git ls-remote --heads origin <C's branch>   # its commit must be the local tip you folded
git push origin --delete <C's branch>       # only if ls-remote printed it
git switch <the branch you started on>   # only if you switched, and it isn't #C's
git switch --detach                      # only in a worktree that has #C's branch or #P's branch from this fold
git worktree remove <path>               # only a worktree of #C's that you aren't in, and only if it's clean
git branch -D <C's branch>               # -D, because git doesn't count a squashed branch as merged
```

`git switch --detach` leaves a worktree on no branch, so #C's branch can be deleted, and #P's is free for the next sibling. In Skye's own folder, if you started on #C's branch, switch to #P's instead.

Set #C's stage to `in-review` ([stages.md](stages.md)): its work is waiting on the parent's PR, whatever was open before.

Deleting both is safe: the work is now the fold commit, which is on GitHub. **GitHub's copy is at another commit:** leave it, and name it in the report, because it holds work the fold doesn't.

**Every child is now folded:** carry on to "Open or update the parent PR". **Some aren't:** open no PR yet.

This step is done when `git log --oneline -1 <P's branch>` shows the fold, it's pushed with its status, #C is `stage:in-review`, and #C's branch is gone, here and on GitHub. Report it, and list each child that still has no fold.

## Later fixes

Once a child is folded, a change to its work is an ordinary commit on #P's branch, followed by `handover` there. The handover is posted on #P, compared with the default branch, and publishing it updates the parent's PR.

## Open or update the parent PR

**A child is neither folded nor closed:** open no PR, and list each one, with what it's waiting on, from its stage label ([stages.md](stages.md)): a plan (no label), a build (`stage:planned` or `stage:building`), open items (`stage:needs-you`), or a fold (`stage:in-review`). A child that's closed but not folded (shipped some other way, or dropped): from `/ship-issue`, step 2 of SKILL.md has asked about it. From `handover`, leave it out, and name it in the hand-back.

Then:

1. Re-run the checks on the whole branch, in the folder that has it (chosen as for a fold): every command under **Checks before committing**. Stop if any fails: fix it on #P's branch, commit, and run `handover` there. Then switch back, if you switched.
2. Follow [publishing.md](publishing.md) from step 1 for #P's branch: check, draft or ready, push (a `handover` of #P's branch then records the status; after a last fold it's already there), then steps 4 and 5, with the changes below. Say that merging closes #P and every child.

3. Remove leftover branches. A folded child may still have a `<C>-*` branch, after a fold whose push failed. Delete it only when merging it into #P's branch would add nothing, so no later commit is lost:

```sh
git merge-tree --write-tree <P's branch> <branch> | head -n 1   # the same tree id as the next command
git rev-parse '<P's branch>^{tree}'
```

Run it for the local branch and for `origin/<branch>`, delete each one that passes (`git branch -D`, `git push origin --delete`), set that child's stage to `in-review` ([stages.md](stages.md)), and name any you keep.

This step is done when #P's PR is open, its link is reported, and each leftover branch is deleted or named.

Changes to publishing.md step 4 for a parent PR:

- **First lines:** `Closes #P`, then a `Closes #C` line for each child, so merging closes all of them.
- **Needs you:** every open item from each handover that counts (publishing.md step 2), under that issue's heading.
- **What changed:** one sentence on the parent's directive. Then a `### #C <child title>` heading for each child, with its files and a short note on each, from that child's latest handover ([finding-the-plan.md](../plan-issue/finding-the-plan.md)). If #P has a handover of its own, add what the commits that aren't folds changed under `### Later fixes`, leaving out the children's files already listed.
- **Differences from the approved plan:** for each child that has a plan ([finding-the-plan.md](../plan-issue/finding-the-plan.md)).
- **Acceptance criteria:** a `### #C <child title>` heading for each child, with its checklist copied word for word and ticked where done.
- **How to test:** a `### #C <child title>` heading for each child, with the manual test steps from its latest handover comment, then #P's own, if it has a handover.
- **Title:** the parent's title. If **Pull requests** says to copy the milestone and labels, use the parent's milestone, and every label from the parent and its children except `stage:` ones.
