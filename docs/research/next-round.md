# Next round

Open problems from the 0.7.0 round. Fix or drop them as evidence arrives.

| Item | What we know | Next step |
| --- | --- | --- |
| [`break-the-loop`](drafts/break-the-loop.md) | Did not clearly beat the plain model. Real loops are hard to stage | Collect real stuck sessions and replay them, or test with a smaller model |
| `taskforce` | In a first comparison, one agent alone was as correct, faster, and cheaper on three small jobs | Test redesigned versions on larger jobs |
| Codex | None of the new skills was run there | Run the same scenarios in Codex |
| Real users | All users so far were scripted | Watch a few beginners use each skill |
| Reddit | Refused automated access, so it is missing from the research | Read a sample by hand |
| Podcasts | Sam Altman, Michael Truell, and Cat Wu are not covered. Andrew Ng and Y Combinator's Lightcone were only reached through secondary sources | Add when transcripts are available |

## Closed

| Item | Outcome |
| --- | --- |
| Security check before shipping | [Tested and not built](../validation/ship-check.md). A plain question found nearly every planted hole. Reopen if a larger app shows a gap |
| `start-small` for loose requests | [Tested and not built](../validation/start-small.md). Asking too late was a bigger problem than building too much, and one extra sentence in the request fixes that |
| `pair-with-me` | [Rewritten and restored in 0.10.0](../validation/improving-retired-skills.md) |
| [`prove-it-works`](drafts/prove-it-works.md) and [`walk-the-diff`](drafts/walk-the-diff.md) | Removed, and [being improved](../validation/improving-retired-skills.md) |
| `rephrase` ambiguity | [Fixed in 0.9.0](../validation/earlier-skills.md#rephrase-revision) |
