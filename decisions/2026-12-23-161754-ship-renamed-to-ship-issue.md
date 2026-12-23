# `/ship` is renamed to `/ship-issue`

Issue: #69

Claude Code's built-in `ship` skill has the same name, and it stopped this repo's skill from loading. So the skill is now `ship-issue`, which matches `draft-issue` and `plan-issue`.

- **No `ship` alias is kept,** because it would keep the name clash.
- **Older decisions and migration entries still say `/ship`,** because they record what was true at the time.
- **Projects set up earlier** move over with migration 4.
