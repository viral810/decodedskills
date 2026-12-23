#!/usr/bin/env python3
"""Summarize results.json: python3 analyze.py [RESULTS_JSON] [reviews|rescore]

"reviews" is the primary scoring; "rescore" is the later scoring of the main runs
from packs without the file-size cue.
"""
import itertools
import json
import statistics as st
import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("results.json")
scoring = sys.argv[2] if len(sys.argv) > 2 else "reviews"
runs = [{**r, "reviews": r[scoring]} for r in json.loads(path.read_text())["runs"] if scoring in r]
DIMENSIONS = ["defects", "recommendation", "evidence", "priorities"]


def total(run):
    return st.mean(sum(r[d] for d in DIMENSIONS) for r in run["reviews"])


def review_mean(name):
    return lambda run: st.mean(r[name] for r in run["reviews"])


def sign_flip(diffs):
    observed = abs(sum(diffs))
    flips = [abs(sum(s * d for s, d in zip(signs, diffs)))
             for signs in itertools.product((1, -1), repeat=len(diffs))]
    return sum(f >= observed - 1e-9 for f in flips) / len(flips)


MEASURES = {
    "rubric total (0-8)": total,
    **{d: review_mean(d) for d in DIMENSIONS},
    "unsupported blockers": review_mean("unsupported_blockers"),
    "errors flagged": lambda r: st.mean(len(x["errors"]) for x in r["reviews"]),
    "rank (lower is better)": review_mean("rank"),
    "answer words": lambda r: len(r["answer"].split()),
    "tokens": lambda r: r["effort"]["tokens"],
    "tool calls": lambda r: r["effort"]["tool_calls"],
    "elapsed seconds": lambda r: r["effort"]["seconds"],
}


def report(cases, label):
    chosen = [r for r in runs if r["case"] in cases]
    pairs = sorted({(r["case"], r["pair"]) for r in chosen})
    find = {(r["case"], r["pair"], r["condition"]): r for r in chosen}
    print(f"\n{label}: {len(pairs)} pairs")
    print(f"{'measure':24}{'baseline':>10}{'skill':>10}{'diff':>9}{'>/=/<':>8}{'p':>7}")
    for name, measure in MEASURES.items():
        base = [measure(find[(*p, "baseline")]) for p in pairs]
        cand = [measure(find[(*p, "candidate")]) for p in pairs]
        diffs = [c - b for b, c in zip(base, cand)]
        counts = f"{sum(d > 0 for d in diffs)}/{sum(d == 0 for d in diffs)}/{sum(d < 0 for d in diffs)}"
        p = f"{sign_flip(diffs):.3f}" if len(pairs) >= 6 else "-"
        print(f"{name:24}{st.mean(base):10.2f}{st.mean(cand):10.2f}{st.mean(diffs):+9.2f}{counts:>8}{p:>7}")


report("ABC", "Main cases")
for case in "ABC":
    report([case], f"Case {case}")
if scoring == "reviews":
    report(["P1", "P2", "P3", "P4"], "Follow-up probes")
print("\nEach run (rubric total by reviewer, rank by reviewer, tokens, tool calls, seconds)")
for r in sorted(runs, key=lambda r: (r["case"], r["pair"], r["condition"])):
    print(r["case"], r["pair"], f"{r['condition']:10}",
          [sum(x[d] for d in DIMENSIONS) for x in r["reviews"]], [x["rank"] for x in r["reviews"]],
          r["effort"]["tokens"], r["effort"]["tool_calls"], r["effort"]["seconds"])
