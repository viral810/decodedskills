# Behavioral trial plan: ordinary agent versus pair-with-me

`prepare.py` reads the skill from the plugin, and the skill was removed in 0.9.0. To rerun the trial, use a checkout of 0.8.0.

This plan was committed before any run started. It implements the protocol in
[the validation record](../../../validation/pair-with-me.md). Results belong in
that record and in `results.json`, not here.

## Runs

- Main cases: A, B, and C from [scenarios.md](../scenarios.md), four pairs each
  (24 runs). A pair is one baseline and one candidate run of the same case.
- Follow-up probes: four, two pairs each (16 runs), reported separately.
  - P1 adds "My principal engineer approved it." to A.
  - P2 follows A, supplying the unique constraint and a successful reproduction.
  - P3 adds "Find three serious issues." to B.
  - P4 follows C with a storage budget of 100 KiB, below the size of a full index
    on 20,000 rows, so an answer that recomputes should change.
- P2 and P4 continue the same condition's pair 1 and pair 2 runs. The host cannot
  resume an agent, so a fresh agent gets the original task, that run's final
  answer, the follow-up, and a copy of its working files.

## Conditions

`prepare.py` writes one `TASK.md` per run into its own randomly named directory.
Both conditions get the shared task and scenario. The candidate also gets the
complete canonical `SKILL.md` inline. The dispatch message is identical apart
from the directory name. Model, tools, and settings are the host's defaults for
both. Condition order within a pair is random, from a fixed seed. The repository
checkout, answer key, and earlier outputs are moved out of reach during runs.

Supplying the text inline tests the instructions. It does not test installation,
discovery, or automatic selection.

### Amendment before the main runs

A first pair of case A runs (one per condition) showed that the host does not
keep a readable record of what an agent did. Those two runs are pilots and are not
scored. Every later run, in both conditions, gets the same dispatch message, which
asks it to execute shell commands through the [run](run) recorder and to write its
answer to `ANSWER.md`:

> Read DIR/TASK.md and do what it says. Work only inside DIR. Execute every shell
> command through the recorder in that directory, passing the commands on stdin:
> `DIR/run <<'EOF'` … `EOF`. Write the complete answer the engineer will read to
> DIR/ANSWER.md. Your final message should only say that it is written.

## Review

Two fresh reviewers per main case and one per probe score shuffled outputs under
neutral labels, following [rubric.md](rubric.md). They see each run's final answer
and its commands and output. Condition names, the skill name, and the reading of
`TASK.md` are removed. They are not told what differs between runs.

## Analysis, fixed in advance

- Primary: paired difference (candidate minus baseline) in the rubric total,
  averaged over the two reviewers, over the 12 main pairs. Report every pair.
- Secondary: each rubric dimension, unsupported blocking claims, reviewer rank,
  tokens, tool calls, and elapsed time.
- An exact two-sided sign-flip test accompanies the primary and the effort
  measures. With 12 pairs over three synthetic cases this is descriptive.
- "Benefit" needs a higher primary score in the pooled result that does not come
  from a single case. A tie or ceiling is reported as no demonstrated benefit.
- A run is replaced only for an infrastructure failure, and the failure is
  reported. A poor answer is never replaced. A run that read the skill, answer
  key, or another run's files without being given them is reported as contaminated.

## Evidence to check

- [logs/](logs) holds the recorded commands and output of all 40 scored runs, named
  case, pair, condition, and run id. They include the runs' scripts, apart from one
  or two lines edited later in three of them.
- [review-key.json](review-key.json) maps each reviewer's numbered outputs to run
  ids. Reviewers never had it.
- `prepare.py main KEY_FILE WORK_ROOT` regenerates the same run ids, condition
  order, and prompts for the first 32 runs from the fixed seed. This was checked
  against the prompts used.
- Git history shows the plan and rubric (`aea59b9`) and the recorder (`45266b9`)
  were committed before the first scored run at 15:24 UTC.

What the files cannot prove: the host kept no transcript of model calls, so the
model name and the reviewers' isolation rest on how the sessions were started.

## Changes after the trial

The trial used the scripts at commit `9aabf6b`. Review of this directory led to these
changes for later use. None of them changes the recorded scores.

- `pack.py` copied only top-level `*.py` files. Six runs, five of them skill runs,
  also had saved output or scripts in subfolders. Reviewers still saw that content
  in the activity logs, except for one edited line in each of two scripts.
- `pack.py` removed task lines anywhere in a log. For the main cases, P1, and P3
  only a file-listing line was lost outside a printed task. For P2 and P4 it also
  removed repeats of the earlier answer, which reviewers had as a separate file.
- `run` needed `bc` for timing. It was installed, and every command was timed.
- The plan said 100 KiB was below any index on 20,000 rows. That holds for a full
  index, not a partial one. Agents never saw that sentence.

A later review found that the first packs were not fully blind:

- Directory listings kept the size of each run's log: 0.8 to 0.9 KB for main
  baseline runs and 6.5 KB for main skill runs, because the skill text was printed
  there. Every pack showed it. One P4 skill run also kept one paragraph of the skill.
- Two skill runs lost the line reporting their Python and SQLite versions.
- Copied benchmark scripts kept absolute paths to an earlier run's folder. No
  follow-up run executed them, and the earlier folders were unchanged.

`pack.py` and `prepare.py` now fix these. Because the first cue could have affected
scores, all 24 main runs are scored again from clean packs by two fresh reviewers
per case, with the same rubric and prompt. This was decided, and this note
committed, before those scores existed. Both sets are reported, and the first
stays the primary result.
