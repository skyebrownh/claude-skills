# Deciding minor choices without asking

Issue: #63

Skye nearly always accepted `/draft-issue`'s recommendations, then had to wait again to approve drafts. So `grilling` gained an opt-in **high-impact only** mode, and `/draft-issue` uses it and creates issues with no draft approval.

- **The bar for asking:** architectural or hard to undo, no basis in the spec, code or conventions, a big change to scope or size, or a new dependency, money, security or data loss. Everything else takes the recommendation.
- **Adopted choices are listed,** in a "Decided without you" section of each created issue ("None" when empty), so they can be read and overturned later. The skill adds the section itself, so issue templates don't change and no project needs a migration.
- **The mode lives in `grilling`,** so other skills can opt in. It's opt-in, so `/new-project` and "grill me" still ask everything.
- **No closing "is anything left open?" check** in that mode, because it would be one more wait.
- **"Ships as" can be adopted** like any other choice.
- **A possible duplicate is always asked,** since it changes whether an issue gets created. The question quotes the comment, because the answer is its only approval.
- **The code lookups stay on `haiku`:** `plan-issue` reads the code again before anything is built.
