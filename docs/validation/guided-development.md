# Guided-development skills validation

Date: 2026-12-23. Covers `explain-it-back`, `walk-the-diff`, and `let-me-try`, added in 0.7.0, and `break-the-loop`, which was tested and not shipped. `walk-the-diff` was removed in 0.8.0. The problems they target come from [this research](../research/developer-pain-points.md).

## Method

Each skill had two scripted scenarios with four or five pass/fail criteria, written before the skill. The [harness](../evaluation/guided-development/) runs real headless Claude Code 2.1.357 sessions, using the harness's default model, against small fixture projects. The skill arm loads this checkout with `--plugin-dir` and invokes the skill by name. The baseline gets the same words without the skill. `let-me-try` has a third arm using Claude Code's built-in Learning output style.

A separate agent graded shuffled, unlabeled transcripts and also gave an overall preference. There were two rounds, so each arm ran twice per scenario. After round one we revised `walk-the-diff` (shorter, decision first) and `let-me-try` (names what to look up, explains the key part when finishing). `explain-it-back` did not change.

## Results

Criteria passed, both rounds combined. "Unclear" counts as not passed.

| Skill | With skill | Plain model | Learning style |
| --- | --- | --- | --- |
| `explain-it-back` | 20/20 | 8/20 | not run |
| `let-me-try` | 16/16 | 11/16 | 12/16 |
| `walk-the-diff` | 18/18 | 12/18 | not run |
| `break-the-loop` (one round) | 9/9 | 8/9 | not run |

Overall preference, which matters more because we wrote the criteria:

- **`explain-it-back`:** preferred in all four comparisons. The plain model asked up to six questions at once and gave away answers.
- **`let-me-try`:** the plain model was preferred in round one because it explained more. After the revision the skill was preferred once and tied once. The Learning style came last in all four comparisons; in one scenario its first hint was most of the answer both times.
- **`walk-the-diff`:** the plain model was slightly preferred in round one, and the two tied after the revision. The plain model already found the weakened test and the removed button. The skill adds a short reading list, what to skim, and a consistent "not asked for" list. This is the weakest case of the three.
- **`break-the-loop`:** the plain model nearly matched it, and was slightly preferred once because the skill removed committed changes without asking. A harder scenario did not produce a loop at all: the plain model found the cause on its first turn. We did not ship it.

## Stress test of `walk-the-diff`

Later the same day we tested `walk-the-diff` on two large, messy changes: about 1,640 changed lines of uncommitted work, and a nine-commit branch compared with a `main` that had moved on. Each hid six problems among mostly harmless edits. Each arm ran three times per change, with two turns.

We set the rule before running: keep the skill only if a blind judge prefers it in at least four of six pairs and it finds at least as many hidden problems as the plain model.

| | With skill | Plain model |
| --- | --- | --- |
| Hidden problems found | 36/36 | 34/36 |
| Preferred by the blind judge | 2 of 6 | 4 of 6 |

**It did not meet the rule.** All four preferences for the plain model were slight, mostly because its answers were shorter and easier to use. One of the two for the skill was clear: in that pair the plain model missed both problems that appear only after merging with `main`. Those are the only two hidden problems either arm missed, and they come from one run.

In one pair the judge wrongly counted a correct commit name against the skill. Reversing that pair would give three of six, which still falls short. Neither arm raised a false alarm about work the request had asked for. Both sometimes named the wrong commit or line.

An earlier set of six branch runs was discarded before grading, because the project's test command had been blocked. The owner decided to remove the skill in 0.8.0. The text is kept as a [draft](../research/drafts/walk-the-diff.md).

The lockfile in the uncommitted-work fixture is invented, so a real `npm ci` would fail there. No session could run that command.

## Triggering

One run per request, with the plugin loaded and no skill named. `walk-the-diff` started for both of its natural requests ("What did it change? Can I commit this?" and "Anything I should look at before I commit?"). It did not start for "What does this diff do?". No skill started for three ordinary requests. This was checked on the first version; its description has not changed since. The other two skills are explicit-only, and their exclusion from automatic use relies on host settings we did not test separately.

## Structural checks

- `python3 scripts/validate.py`: passed, one plugin and nine skills. It now also rejects unquoted descriptions that are not valid YAML, a mistake found while writing these skills.
- `claude plugin validate --strict plugins/engineering`: passed and listed all nine skills, with one directory warning about a missing icon.

## Limits

- This is a smoke test: two runs per arm, one model, one host, scripted users, and small fixtures. It shows different behavior, not better learning or fewer defects.
- The same project wrote the criteria, fixtures, and skills, so high criteria scores partly show that the skills do what their specs say.
- Graders were models. The Learning style's transcripts contain recognizable phrases, so blinding there was incomplete.
- Codex, marketplace installation of 0.7.0, and real beginners are untested.
- With the skill, `explain-it-back` does not remind the user about untracked files or the exact fix, which the plain model sometimes did.
