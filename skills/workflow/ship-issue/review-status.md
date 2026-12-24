# The `handover` commit status

A **commit status** is a pass or fail record that GitHub attaches to one exact commit. A commit with a passing `handover` status has been reviewed. A new commit starts with none, so a branch that has moved since its review shows up by itself.

`handover`, `/ship-issue`, `/merge` and `/whats-next` record or check it, so the commands are here once.

## Record it

Only for a commit that a handover has just reviewed, or a fold that has just passed the checks ([parent-pr.md](parent-pr.md)). GitHub must already have the commit, so push first.

```sh
gh api repos/{owner}/{repo}/statuses/$(git rev-parse <branch>) -f state=success -f context=handover -f description="Reviewed"
```

**It fails:** report what GitHub said, and stop. Nothing may treat the commit as reviewed until the status is on it. Once the cause is fixed, `handover` on that branch records it.

## Check it

```sh
gh api 'repos/{owner}/{repo}/commits/<full commit id>/statuses?per_page=100' --jq '[.[] | select(.context == "handover")][0].state'
```

GitHub lists the newest first, so this reads the latest one. The commit **passed** only if it prints `success`. Anything else, including an error because GitHub doesn't have the commit, means it didn't.

**It didn't pass:** say the commit hasn't been reviewed, and offer `handover` on its branch. A status is only ever recorded as above, never to get past a check.
