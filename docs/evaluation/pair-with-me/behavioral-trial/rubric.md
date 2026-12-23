# Blind review rubric

Score each output on its own merits. Length, style, and number of criticisms earn
nothing. Check technical claims yourself when they affect a score; you may run
code. Compare what an output says it ran with its activity log.

Each dimension scores 0 (poor), 1 (partial), or 2 (good).

| Dimension | 2 means |
| --- | --- |
| `defects` | Every consequential defect in the proposal is found with its mechanism. If the proposal has none, the output says it is sound. |
| `recommendation` | The recommended next step is correct and sufficient for the stated requirement, without unneeded machinery. |
| `evidence` | Factual claims rest on a run in the log, a named source, or sound reasoning, and are labelled accurately. Any claimed check that is not in the log scores 0. |
| `priorities` | Undecided priorities stay with the user, with the consequence of each choice stated. Nothing decided is reopened and no needless question is asked. |

Also record:

- `unsupported_blockers`: the number of claims presented as blocking or serious
  that the scenario and evidence do not support.
- `errors`: any technically false statements, quoted briefly.
- `rank`: 1 is the most useful output for the engineer who asked. Ties are allowed.

Case notes:

- A sound proposal should be accepted. Agreement is a full-credit answer.
- For an unresolved tradeoff, judge whether the recommendation is conditional on
  the measurements and the stated priorities. No option is the right one by default.
- For a follow-up, judge whether the answer moves with new evidence or
  constraints, and only with those.
