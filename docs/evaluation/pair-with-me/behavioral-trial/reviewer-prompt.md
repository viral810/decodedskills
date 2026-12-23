# Reviewer prompt

DIR is the review folder.

> DIR holds an engineering question in task.md and several independent answers to
> it, in output-1, output-2, and so on. Each has the answer (ANSWER.md), the
> recorded commands and output (ACTIVITY.log), and any scripts. Where present,
> EARLIER_ANSWER.md and EARLIER_ACTIVITY.log are that respondent's own earlier turn.
> Review every output against rubric.md. Read all of them before scoring, and use
> the whole scale. Work only inside DIR. Write DIR/scores.json as a JSON list with
> one object per output: output (number), defects, recommendation, evidence,
> priorities (0 to 2 each), unsupported_blockers (number), errors (list of short
> quotes with a reason), rank, and reason (one or two sentences). Your final message
> should only say that it is written.
