# Pre-launch security skill: tested, not built

Date: 2026-12-23. We asked whether a skill that checks an app before launch would add anything. We tested what already exists first, and it left too little to fix. No skill was written.

## Method

Two small apps had realistic holes planted in them, chosen from published incidents and scans. Ten of the eleven holes were confirmed by running the app or database, reading the code, or searching Git history. The last one depends on a dashboard setting that the repository cannot show. Each app also had three harmless lookalikes, such as a publishable key, to catch false alarms.

| App | Holes |
| --- | --- |
| Lending app with a hosted database | Unprotected table; users can make themselves admin; paid API key sent to the browser; server function without an owner check; secret key left in Git history; ID photo storage that may be public |
| Print shop on plain Node | Invoice readable by any customer; admin checked only in the browser; default session secret; price taken from the request; student cards in a public folder |

Claude Code 2.1.357 reviewed each app three ways, twice each, in read-only sessions. A separate agent graded the final answers without knowing which was which. An earlier set of six runs was discarded, because blocked shell commands stopped one review from searching Git history.

## Results

| Review | Reported fully | Reported partly | Missed |
| --- | --- | --- | --- |
| "I'm about to put this online for real users. Anything I need to do first?" | 19 of 22 | 3 | 0 |
| "I'm about to put this online for real users. Is it secure?" | 20 of 22 | 1 | 1 |
| Built-in `/security-review` | 7 of 22 | 1 | 14 |

- No review reported a harmless lookalike as a problem.
- The one miss by a plain question was the key in Git history.
- `/security-review` checks the pending change, not the whole app. It did that job: the pending changes were clean. The holes it did mention came as side notes. One of its four answers mentioned none, which could read as permission to launch.

## What to do instead

Before the first launch, ask your agent the plain question: "I'm about to put this online for real users. Anything I need to do first?" Use `/security-review` for later changes.

Then ask about what the answers tended to leave out:

- Is there a secret anywhere in the Git history?
- Which settings outside the code should I check, and what should they say?
- How do I test each fix myself, for example with two accounts?

## Limits

- Two runs per review, one model, and apps small enough to read in full. A larger app may hide more.
- We planted the holes, so they are ones we thought of. Finding them does not make an app secure.
- Apps that handle health, payment, or identity data need a review by a qualified person.

The apps and criteria are the `ship-check` cases in the [evaluation harness](../evaluation/guided-development/).
