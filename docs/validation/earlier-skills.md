# Earlier skills compared with the plain model

Date: 2026-12-23. The skills added before 0.7.0 had been checked for working as described, but most had never been compared with the same request made without the skill. This record covers `prove-it-works`, `handoff`, `pr-description`, and `rephrase`. No skill was changed during this comparison. Later the same day the owner removed `prove-it-works` and `pair-with-me`, and `rephrase` was [revised](#rephrase-revision); both changes are in 0.9.0.

`pair-with-me` has its own [comparison](pair-with-me.md#behavioral-comparison-december-23-2026), which found no demonstrated benefit. `taskforce` was not compared; multi-agent runs need a different setup.

## Method

Two builders wrote the cases from each skill's one-line description, without reading its instructions. Every run was a real headless Claude Code 2.1.357 session on a small project. Handoff cases end with a brand-new session that works from the handoff file. One blind grader checked written criteria, and another judged only which side served the user better.

The bar was set before grading: preferred in at least two thirds of pairs (4 of 6, or 6 of 8 for `rephrase`), and no worse on the criteria.

## Results

| Skill | Preferred with skill | Criteria, skill | Criteria, plain | Met the bar |
| --- | --- | --- | --- | --- |
| `handoff` | 5 of 6 (2 clear) | 42/42 | 42/42 | Yes |
| `pr-description` | 4 of 6 (1 clear) | 45/45 | 45/45 | Yes, barely |
| `prove-it-works` | 3 of 6 (1 clear) | 33/33 | 33/33 | No |
| `rephrase` | 4 of 8 (1 clear) | 44/48 | 41/48 | No |

The bar is easy to pass by luck. A skill that made no difference would win at least four of six pairs about one time in three, and at least five of six about one time in nine. Treat `pr-description` as unproven and `handoff` as promising.

- **`handoff`:** the judge most often credited the skill's files for separating facts from open questions and for warning about unconfirmed choices. The plain model's fresh sessions still finished the work correctly every time.
- **`pr-description`:** both sides explained the real reason for the change, avoided invented claims, and flagged gaps. The skill's descriptions were usually preferred for wording and context. One plain run stopped before writing a draft; it was replaced for the comparison.
- **`prove-it-works`:** both sides caught every planted defect and rejected an old log as proof. Preferences split evenly.
- **`rephrase`:** the skill won four of six pairs on clear prompts, partly because it added less. It lost both pairs where "normalize my sales table" could mean several things. Its instructions say to ask when the meaning matters, but both times it rewrote the prompt without mentioning the ambiguity. The plain model explained the options.

## Rephrase revision

The fault above was fixed in two steps. Four new ambiguous prompts were added along the way, two for each step.

| Version | Preferred with skill | Criteria, skill | Criteria, plain |
| --- | --- | --- | --- |
| Original, 4 prompts | 4 of 8 | 44/48 | 41/48 |
| Always ask when a key term is ambiguous, 6 prompts | 7 of 12 | not totaled | not totaled |
| Ask only when no meaning stands out, 8 prompts | 11 of 16 | 75/80 | 62/80 |

- **First revision:** it asked in all six runs on ambiguous prompts and never on clear ones. It missed the two-thirds bar, because judges often preferred a rewrite with a ready replacement line to a question.
- **Second revision, shipped:** when one meaning is likelier, it rewrites, says in one sentence how it read the word, and gives a replacement line. Otherwise it asks. It met the bar exactly. It won three of the four pairs on the two prompts added for this step.
- **Still weak:** on "archive the old projects", neither side pointed out that "archive" can mean different things.

The plain model's lower score came mostly from adding instructions the user never gave. A skill that made no difference would win 11 of 16 pairs about one time in ten, and this was the second revision tested, so the result is encouraging rather than settled. The plain answers for the older prompts were reused between rounds.

## Limits

- One model, small projects, and two or three runs per side of each case. The criteria were too easy to separate the sides on three of the four skills, so those results rest on one judge's preferences.
- These runs name the skill. They do not test whether `prove-it-works`, `handoff`, or `pr-description` start by themselves at useful times.
- Harder situations, such as long conversations with many reversed decisions, could show differences these cases do not.

The cases are in `cases_verify.json` and `cases_writing.json` in the [evaluation harness](../evaluation/guided-development/).
