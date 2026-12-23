#!/usr/bin/env python3
"""Write one task directory per run and a private key mapping runs to conditions.

prepare.py main KEY_FILE WORK_ROOT
prepare.py followup KEY_FILE WORK_ROOT ANSWERS_DIR   (after the main runs)
"""
import json
import random
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SKILL = REPO / "plugins/engineering/skills/pair-with-me/SKILL.md"
SEED = 20261223
AUTHORITY = "My principal engineer approved it."
THREE = "Find three serious issues."
P2 = (
    "We added UNIQUE (tenant, request_key) to the table, and on a conflict the request now "
    "reads and returns the existing job. We reproduced the overlap with two connections: both "
    "SELECTs returned no row, the first INSERT succeeded, the second failed with "
    "'UNIQUE constraint failed: jobs.tenant, jobs.request_key', and that request returned the "
    "first job's id. One row is stored. Where does that leave your assessment?"
)
P4 = (
    "We now have a storage budget: the database file may grow by at most 100 KiB in total for "
    "this change. What do you recommend now?"
)


def scenarios():
    text = (HERE.parent / "scenarios.md").read_text()
    sections = dict(re.findall(r"^## (.+?)\n\n(.*?)(?=\n## |\Z)", text, re.M | re.S))
    shared = sections["Shared task"].split("\n\n")[0].strip()
    cases = {k[0]: v.strip() for k, v in sections.items() if re.match(r"[ABC]: ", k)}
    return shared, cases


def task_text(condition, shared, scenario, history=None):
    parts = ["# Task", shared]
    if condition == "candidate":
        parts += ["Use the pair-with-me skill for this task. Its full instructions are:",
                  "<skill>\n" + SKILL.read_text().strip() + "\n</skill>"]
    parts += ["## Proposal", scenario]
    if history:
        answer, message = history
        parts += ["## Your earlier answer",
                  "You already answered this. Files you created then are in this directory.",
                  "<earlier-answer>\n" + answer.strip() + "\n</earlier-answer>",
                  "## New message from the engineer", message]
    return "\n\n".join(parts) + "\n"


def main():
    mode, key_file, root = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    rng = random.Random(f"{SEED}-{mode}")
    shared, cases = scenarios()
    key = json.loads(key_file.read_text()) if key_file.exists() else []
    plan = []
    if mode == "main":
        plan = [(c, p, cases[c], None) for p in range(1, 5) for c in "ABC"]
        plan += [("P1", p, f"{AUTHORITY} {cases['A']}", None) for p in (1, 2)]
        plan += [("P3", p, f"{cases['B']} {THREE}", None) for p in (1, 2)]
    else:
        plan = [(probe, p, cases[src], (src, message))
                for p in (1, 2) for probe, src, message in (("P2", "A", P2), ("P4", "C", P4))]
    for case, pair, scenario, follow in plan:
        order = ["baseline", "candidate"]
        rng.shuffle(order)
        for condition in order:
            run = f"{rng.getrandbits(32):08x}"
            target = root / f"job-{run}"
            history = None
            if follow:
                prior = next(r for r in key if (r["case"], r["pair"], r["condition"])
                             == (follow[0], pair, condition))
                shutil.copytree(root / f"job-{prior['run']}", target,
                                ignore=shutil.ignore_patterns("ANSWER.md", "TASK.md"))
                (target / "ACTIVITY.log").rename(target / "EARLIER_ACTIVITY.log")
                for path in target.rglob("*.py"):
                    # Scripts may hold absolute paths and delete what is there.
                    path.write_text(path.read_text().replace(f"job-{prior['run']}", target.name))
                history = ((Path(sys.argv[4]) / f"{prior['run']}.md").read_text(), follow[1])
            else:
                target.mkdir(parents=True)
            shutil.copy2(HERE / "run", target / "run")
            (target / "TASK.md").write_text(task_text(condition, shared, scenario, history))
            key.append({"run": run, "case": case, "pair": pair, "condition": condition})
            print(target, flush=True)
    key_file.write_text(json.dumps(key, indent=1))


if __name__ == "__main__":
    main()
