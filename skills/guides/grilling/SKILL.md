---
name: grilling
description: How to interview Skye in rounds of numbered questions with recommended answers until every decision is settled. Use when drafting an issue or plan with her, when a skill says to interview her, or when she asks to be grilled on an idea.
---

# Grilling: interview Skye until nothing is left open

The goal is a shared understanding, with every decision made by Skye (or, high-impact only, listed for her to correct) and every fact found by you. Put each step below on the task list.

## High-impact only

A calling skill can ask for less, by saying to follow this skill **high-impact only**. Without those words, as when Skye says "grill me", ask every decision.

**Ask** a decision when any of these is true:

- it's architectural or hard to undo;
- nothing in the spec, the code or the project's conventions points to an answer;
- it changes the scope or size of the work a lot;
- it involves a new dependency, money, security or data loss;
- the calling skill names it as always asked.

**Adopt** every other decision: take your recommended answer as settled, and list it with its reason. The calling skill records that list, so Skye can see each choice made for her and correct it.

## 1. Map the decisions as a tree

List the decisions the work needs. Some depend on others (where a file goes depends on whether it's needed at all), so track them as a **tree**: each decision branches into the decisions that hang off it.

The **frontier** is every open decision whose parents are already settled: the questions you can ask now without guessing at answers you haven't heard yet.

This step is done when every decision you can see is on the tree, and you know which ones are on the frontier.

## 2. Look up facts in subagents

A **fact** is anything you could find by looking (the test command, whether a file exists, how recent PRs were merged). Look facts up yourself, because asking Skye for something the repo already shows wastes her time. A **decision** is a choice that's Skye's to make, so it goes to her, unless high-impact only mode adopts it.

For each frontier question that needs a fact, start a read-only **Explore** subagent on the `haiku` model to find it, because a lookup only reports what it found and you check that against the question. Subagents run alongside you, so the interview keeps moving. A running lookup counts as an open parent: only the questions that depend on it wait for it, and the rest are asked now.

This step is done when every fact the frontier needs has been found, or has a lookup running.

## 3. Ask the whole frontier

Ask every frontier question in one round, however many there are (high-impact only, adopt the ones that don't meet the bar, and send no round if none does). Holding questions back only adds rounds. For each question:

- **Number it,** so Skye can answer by number.
- **Give your recommended answer and its source** (a file, a command, a convention, or your reasoning).
- **Word it so "yes" accepts the recommendation,** so agreeing costs her one word.

For example:

> 1. **Tests:** `uv run python manage.py test` (from README). Use that?
> 2. **Merge style:** squash, since recent merges each add one commit ending `(#N)`. Keep squashing?

A question that depends on another still open, in this round or in a running lookup, waits for a later round, because its answer could change. Skye can reply "all yes", or with a number and a correction.

This step is done when the round is sent and Skye has answered it, or there was nothing to ask.

## 4. Update the tree and repeat

Record each answer and each adopted choice. A settled decision can unblock new questions, close a branch that no longer applies, or raise a decision nobody had seen. Recompute the frontier, collect any lookups that have reported, and go back to step 3.

This step is done when the frontier is empty: every branch visited and nothing silently assumed.

## 5. Confirm and summarise

**High-impact only:** skip this step, and hand the answers and the adopted list to the calling skill. A closing check would be one more wait, which this mode exists to avoid.

Ask Skye to confirm that nothing is left open. If she raises something, add it to the tree and go back to step 3. Once she confirms, summarise the decisions, grouped as the tree groups them, with each one's answer.

This step is done when Skye has confirmed nothing is left open and seen the summary.
