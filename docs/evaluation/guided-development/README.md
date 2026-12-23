# Guided-development evaluation

Runs scripted conversations in real headless Claude Code sessions against throwaway fixture projects. Needs Linux, Python 3.11+, a signed-in `claude` CLI, and Node 22.13+ for the Node fixtures. It uses your model quota.

```sh
python3 run.py --case explain-it-back-a --arm baseline --out /tmp/evals/explain-it-back-a/baseline
python3 run.py --case explain-it-back-a --arm skill --out /tmp/evals/explain-it-back-a/skill
```

Turns and criteria are in `cases.json`. Give graders `transcript.md`, `changes.diff`, and `git.txt` under neutral names; `meta.json` and `raw/` reveal the arm.

The `break-the-loop` and `walk-the-diff` cases now run only as baselines, because those skills are [drafts](../../research/drafts/) and not in the plugin. `break-the-loop-c` did not produce the loop it was meant to. The `start-small` cases are also baseline only, because [no skill was built](../../validation/start-small.md).

`walk-the-diff-c` and `-d` are large, messy changes with several problems buried in mostly mechanical work. Files can be edited there, but the shell is limited to reads and the test command.

The `ship-check` cases are read-only security reviews of apps with planted holes; all keys in them are invented. They have two extra arms: `baseline-asked` asks directly whether the app is secure, and `builtin` runs Claude Code's `/security-review`. No skill was built, so there is no `skill` arm; see the [results](../../validation/ship-check.md).

`cases_verify.json` and `cases_writing.json` hold cases for four earlier skills, with their projects in the matching `fixtures_*.py` files. See the [results](../../validation/earlier-skills.md).

`cases_pair.json` holds design decisions, and `cases_taskforce.json` holds jobs for teams of agents, with hidden acceptance tests and a `solo` arm for one agent working alone.

Other results are in the [validation record](../../validation/guided-development.md).
