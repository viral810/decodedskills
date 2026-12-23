# Improving retired skills

Date: 2026-12-23. `walk-the-diff`, `prove-it-works`, and `pair-with-me` were removed because they did not beat the plain model. The owner then asked us to improve skills instead of removing them. This record covers that work.

## Method

1. One author per skill read why it had lost and wrote several versions, each with a different idea.
2. A blind judge ranked the versions and the plain model on known projects. The best version moved on, after a second round of writing where needed.
3. The chosen version was frozen and run on new projects its author had never seen. A blind judge gave preferences and a separate blind grader checked written criteria.
4. A skill returns only if it is preferred in at least two thirds of the unseen pairs and does no worse on the criteria.

Runs were real headless Claude Code 2.1.357 sessions with one model.

## Results

| Skill | First versions, known projects | Best version, known projects | Unseen projects | Criteria, skill vs. plain | Status |
| --- | --- | --- | --- | --- | --- |
| `pair-with-me` | 2 of 6 | 6 of 6 | **5 of 6** | 48/51 vs. 46/51 | Restored in 0.10.0 |
| `walk-the-diff` | 6 of 6 | 6 of 6 | 3 of 6 | 62/69 vs. 60/69 | Being refined |
| `prove-it-works` | 2 of 6 | 6 of 6 | 3 of 6 | 41/48 vs. 38/48 | Being refined |

Numbers are how often the version was preferred to the plain model.

**Known projects flattered every skill.** All three swept them, and only one passed on new ones. Choosing the best of several versions on the same tests, with the judge's comments in hand, makes a high score easy to reach.

## What changed in `pair-with-me`

- **Dropped:** versions that asked a question before answering, kept to a very short verdict, or agreed on a decision rule first. Judges found that they cost a turn, lost detail, or felt like procedure.
- **Kept:** answering at once, putting the best version of each option through the same real cases, and asking what the user would have to care about for the other option to be right.
- **On unseen projects:** it won all three pairs about a slow page and two of three about removing a lock. The loss came from changing its answer under pressure for a rare case it had already dismissed.

After testing, only the one-line description changed. The tested one started the skill by itself in one of four fitting requests. The new one started it in four of five, and in none of six ordinary requests, with one run each.

## Limits

- Six unseen pairs per skill. A skill that made no difference would win at least five of six about one time in nine.
- It is slower. On the slow-page project the first answer took up to four minutes, against 35 to 66 seconds without the skill, because it runs more experiments.
- One export error cut an answer short in one pair. It was found and the pair was judged again from the full text.
- One model, scripted users, and one judge per round. Codex was not tested.

The `pair-with-me` cases are in `cases_pair.json` in the [evaluation harness](../evaluation/guided-development/). C and D were the unseen ones.
