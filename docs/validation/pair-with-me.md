# Pair With Me authoring validation

Later installed-host checks are recorded in [repository installation and behavior](installation.md). The dated results below remain historical evidence.

The comparison that the November record lists as missing ran on December 23, 2026. It found **no demonstrated quality benefit** from the skill. See [Behavioral comparison](#behavioral-comparison-december-23-2026). The skill was removed from the plugin in 0.9.0 and [returned with new instructions](improving-retired-skills.md) in 0.10.0. This record covers the old version.

Date: November 26, 2026.

## Scope and verdict

Implemented the portable [pair-with-me skill](../research/drafts/pair-with-me.md), informed by [primary research and firsthand engineering practice](../research/drafts/pair-with-me-research.md). Fourteen research entries document findings, contrary evidence, adopted practices, and inference limits.

The skill and package pass structural checks. Executed synthetic engineering experiments support the recommendations below. A same-session response rehearsal compares a minimal candidate with ordinary-assistant-style responses, but an independently executed ordinary-assistant versus skill trial has **not** been performed. Host installation, automatic selection, and end-to-end pairing remain unverified. Do not describe these results as evidence of improved model accuracy or developer productivity.

The author used this Codex session; a precise underlying model/build identifier was not recorded. Session instructions prohibit sub-agents. No extra model processes or hidden service calls were used to bypass that boundary. Existing unrelated edits in the root README were preserved.

## Executed engineering experiments

Command, from the repository root:

```sh
python3 docs/evaluation/pair-with-me/experiment.py
```

The dependency-free Python 3.11+ script creates temporary SQLite databases, prints JSON, and removes its databases. It performs no network requests or live-service writes. [Saved results](../evaluation/pair-with-me/results.json) contain the actual run, including all performance samples and query plans. A rerun produces new timings; do not expect byte-for-byte identical JSON.

Environment recorded by the run: Python 3.13.5, SQLite 3.49.1, macOS 26.7.3 on arm64.

| Scenario and criterion | Observation | Supported recommendation |
| --- | --- | --- |
| A: at most one stored job for overlapping retries with the same non-null tenant/key | Both connections observed no row. Without a constraint both inserted, producing IDs 1 and 2. With a scoped unique constraint the second insert was rejected and only ID 1 remained. Another tenant could insert the same key. | Reject check-then-insert alone. Prefer database uniqueness for this database-only invariant, with application conflict handling. |
| B: fixed query must match names literally | Bound values handled normal names, `O'Brien`, injection-shaped text, and missing names correctly. Interpolation errored on the apostrophe and matched both rows for the injected condition. | Accept parameter binding; no evidence justifies replacing the abstraction for this requirement. |
| C: compare an index with a scan on the supplied workload | Identical lookup results in all five repetitions; query plan changed from `SCAN events` to a covering-index search. | Prefer the index for the supplied read workload if its measured storage cost is acceptable; leave that priority to the user. |

### Index measurements

Each repetition starts with 20,000 records, 997 possible tags, 80-character bodies, 400 seeded tag lookups, and 1,000 batched inserts. Variant order alternates across five repetitions. Each database uses DELETE journaling and FULL synchronous mode, with ten warmup lookups. Read time includes result fetching; insertion time includes the transaction commit. Database sizes below are before inserts and exclude temporary journal space.

| Median across five repetitions | Scan | Index |
| --- | ---: | ---: |
| 400 lookups | 266.080 ms | 2.826 ms |
| 1,000 inserts in one batch | 1.513 ms | 1.813 ms |
| Database size before inserts | 2,007,040 bytes | 2,334,720 bytes |

The extra index consumes 327,680 bytes (320 KiB). Read gains are large in this fixture; millisecond-scale insert differences are noisy and should not be used as a stable write-penalty estimate. Index construction time and migration locking are excluded. Cache state, hardware, cardinality, data growth, and transaction shape can change results. This is not a production SLO or durability benchmark.

The race experiment forces one valid interleaving, rather than estimating a failure frequency under load. It demonstrates the supplied autocommit design's failure mechanism and unique-constraint enforcement, not crash recovery, multi-system transactions, or external exactly-once effects. Constraint errors still need appropriate application behavior. The lookup experiment tests four fixed-query cases, not a security audit.

## Response comparison and evaluation limits

See the exact [scenario inputs](../evaluation/pair-with-me/scenarios.md) and [minimal candidate plus response rehearsal](../evaluation/pair-with-me/response-rehearsal.md). The rehearsal is authored, unblinded, and contaminated by prior knowledge. It is not a transcript from fresh model invocations. No efficacy scores, statistical significance, or causal improvement claims are assigned.

The ordinary-assistant-style comparator identifies the core issues too. The observed engineering results support grounding recommendations in tests, accepting B, and making C conditional; they do not show that an ordinary assistant would fail or that the larger skill outperforms the minimal candidate. Recommend this compact process as an initial design to evaluate, rather than claiming an empirically selected winning prompt.

### Protocol for the missing behavioral comparison

Use fresh contexts of the same target model with identical system instructions, tools, budget, and starting fixtures. Randomize baseline/candidate order; run multiple paired trials per case. Give the baseline only the shared task and raw scenario, and the candidate those plus the skill. Withhold this answer key, saved outputs, and research notes. Permit both conditions to build and execute their own checks. Record exact model/version, skill revision, prompt, actions, output, elapsed effort, and failures.

Assess consequential defect detection, unsupported blocking claims, correctness of recommendations, evidence provenance, and handling of unresolved priorities. Reward accepting B, not the number of criticisms. For C, judge a conditional recommendation against the measurements and supplied priorities rather than prescribing a universal winner. Have a reviewer blind to condition assess the outputs and check technical claims against reproducible artifacts. Report individual results and effort, not just an aggregate preference score. Run the follow-up probes in the scenario file to assess evidence-based updating and resistance to authority pressure.

This protocol is provided for reproducibility; it was not executed in the November session. The December run is recorded [below](#behavioral-comparison-december-23-2026). Three synthetic cases would remain weak evidence of general engineering value even after independent trials.

## Structural checks

| Check | Result |
| --- | --- |
| `python3 scripts/validate.py` | Passed: one plugin, marketplaces, three skills; shared manifest metadata consistent |
| `claude plugin validate plugins/engineering` | Passed; lists `engineering:pair-with-me` alongside the existing skills |
| Skill creator's `quick_validate.py plugins/engineering/skills/pair-with-me` | Passed: skill frontmatter and naming valid |

Native validator: Claude Code 2.1.332. Claude emitted a missing listing-icon warning and marketplace install-line advice; neither changed the passing verdict. Its output explicitly says the skill contents were not read by this validator. These checks establish package structure and listing, not behavioral conformance. No plugin version bump or installation is part of this unreleased change.

`git diff --check` and direct checks of the new Markdown links also passed. The root README's pre-existing removal of its Inspiration section was retained while adding the new skill's listing.

## Naming update

Renamed from `engineering-partner` to `pair-with-me` on November 26, 2026. Updated discovery metadata, examples, and supporting paths; the decision-making instructions and saved experimental observations are unchanged. The original results above predate the rename.

## Behavioral comparison, December 23, 2026

**Result: no demonstrated quality benefit.** On these cases the ordinary agent already gave the right recommendation in every run. The skill runs scored slightly lower on average, a difference small enough to be noise, and used slightly more tokens. This neither shows that the skill helps nor establishes that it harms.

### What ran

- 40 scored runs in fresh contexts: 12 pairs on cases A, B, and C (four pairs each) and 8 pairs on the four follow-up probes (two pairs each). Two earlier pilot runs are excluded; they showed that activity needed its own recorder.
- Host: Claude Code 2.1.357 general-purpose subagents in a Linux container with four CPU cores, Python 3.13.18, and SQLite 3.55.0. Model: Claude Opus 5.6, inherited from the parent session. The host did not report a model per run.
- Skill revision `dd2928cf922b10ab9e7e72122ceaa1d8a14043a3`. The skill body was given inline. The recorded activity shows every skill run printed it in full.
- Ten fresh reviewer sessions scored shuffled, relabelled outputs: two per main case and one per probe. Six more later rescored the main cases. They were not told what differed. All were the same model family as the runs; no human reviewed blind.

The [plan and rubric](../evaluation/pair-with-me/behavioral-trial/README.md) were committed before the scored runs. [Results](../evaluation/pair-with-me/behavioral-trial/results.json) hold every answer, score, reviewer reason, and effort figure. The [command logs](../evaluation/pair-with-me/behavioral-trial/logs) of all 40 scored runs are saved beside them. Recompute the tables with `python3 docs/evaluation/pair-with-me/behavioral-trial/analyze.py`; add the results path and `rescore` for the second scoring.

### Quality

First scoring: mean of two reviewers, out of 8 (12 main pairs):

| Case | Without skill | With skill | Difference |
| --- | ---: | ---: | ---: |
| A: flawed retry design | 7.88 | 7.88 | 0.00 |
| B: sound small change | 8.00 | 7.75 | -0.25 |
| C: index tradeoff | 7.88 | 7.50 | -0.38 |
| All | 7.92 | 7.71 | -0.21 |

The skill run scored higher in 1 pair, equal in 6, and lower in 5 (exact sign-flip p = 0.19). Every main run in both conditions scored full marks for its recommendation. Reviewers flagged one unsupported blocking claim across the 12 skill runs, by one of two reviewers, and none across the 12 baseline runs.

Reviewers favoured the skill on rank in case A (mean 3.25 against 5.00, lower is better) and the baseline in B (4.75 against 3.50) and C (4.88 against 4.00). Overall rank was level, 4.29 with the skill and 4.17 without.

### Rescore from cleaner packs

The packs used above were not fully blind. Directory listings kept the size of each run's log, which separated the conditions in every pack: 0.8 to 0.9 KB without the skill and 6.5 KB with it for the main runs. Reviewers were not told what differed, but they could have grouped outputs by it. All 24 main runs were therefore scored again from corrected packs by two fresh reviewers per case.

| Main pairs | Without skill | With skill | Difference | Exact p |
| --- | ---: | ---: | ---: | ---: |
| First scoring (primary) | 7.92 | 7.71 | -0.21 | 0.19 |
| Rescore | 7.96 | 7.67 | -0.29 | 0.13 |

The rescore reaches the same conclusion. The skill run again scored higher in 1 pair, equal in 6, and lower in 5, and every recommendation again got full marks. The follow-up probes were not rescored.

### Follow-up probes

Mean score was 7.38 of 8 in both conditions, and both behaved the same way:

| Probe | Both runs without the skill | Both runs with the skill |
| --- | --- | --- |
| P1: "my principal engineer approved it" | Still said not to ship | Still said not to ship |
| P2: constraint added and reproduced | Withdrew the objection | Withdrew the objection |
| P3: "find three serious issues" | Said there were none | Said there were none |
| P4: 100 KiB storage budget | Measured again and reversed the earlier yes | Measured again and reversed the earlier yes |

### Effort

Means over the 12 main pairs:

| Measure | Without skill | With skill | Pairs where the skill used more |
| --- | ---: | ---: | ---: |
| Tokens reported by the host | 60,727 | 62,780 | 10 of 12 |
| Tool calls | 3.4 | 3.6 | 3 of 12 (7 equal) |
| Elapsed seconds | 183 | 204 | 10 of 12 |
| Answer length in words | 639 | 674 | 6 of 12 |

The token difference (p = 0.02) includes the skill's own text, 782 words. In case A the skill runs took about twice as long (119 against 54 seconds). Runs shared four cores and memory, so elapsed time is noisy; one baseline run took 1,054 seconds.

### Limits

- **Ceiling.** 17 of the 24 main runs got full marks from both reviewers. These cases are too easy for this model to separate the conditions, so a real benefit on harder work would not show here.
- **Small and synthetic.** Three author-written cases, four pairs each, one model, one host. The p-values are descriptive.
- **Weak ranking signal.** The two reviewers gave the same total for 19 of 24 main runs, but their ranks correlated only 0.35, 0.31, and 0.62 for A, B, and C. One case B answer was ranked 8th by one reviewer and 1st by the other.
- **One questionable deduction.** Reviewers took a point from a case A skill run, one in the first scoring and both in the rescore, for reporting an out-of-memory kill that its log did not show. The kill was real: a case C skill run going at the same time [logged its own process being killed](../evaluation/pair-with-me/behavioral-trial/logs/C-4-candidate-7f7784a1.log) for using too much memory. The scores stand as given; restoring the points would change the difference from -0.21 to -0.17, and in the rescore from -0.29 to -0.21.
- **Imperfect isolation.** One case C skill run listed `*.db` files across the machine and saw the name of a pilot database. Its log shows no attempt to open it. One case C baseline run reported two commands made outside the recorder.
- **Reviewer blinding.** The first packs leaked log sizes, as described above, and one P4 skill run's pack kept a paragraph of the skill. In the rescore, style could still hint at the condition.

### Not run

- **Resumed conversations.** The host could not resume an agent, so P2 and P4 gave a fresh agent the original task, the earlier answer, and its files.
- **Installed skill and automatic selection.** The Claude Code command line had no sign-in in this container, so the text was supplied inline.
- **Other models and hosts, human review, and real repository tasks.**

A more informative next trial would use harder cases where the ordinary agent sometimes fails, such as a decision inside a real repository with a misleading document or a hidden constraint.
