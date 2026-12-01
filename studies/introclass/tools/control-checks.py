#!/usr/bin/env python3
"""control-checks.py ASSIGNMENT... [--n 30]: a control on the deciding checks' verdicts on student versions.

For each assignment, N student versions are drawn with a fixed seed and run once more under both deciding
checks, a few at a time on a quiet machine, under names that begin quiet-. Each verdict is compared with the
one from the main run. Reads verdicts only; enters the counts in the assignment's record."""
import importlib.util
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location("ic", os.path.join(HERE, "ic.py"))
ic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ic)
ic.RUN_SLOTS = 4

args = sys.argv[1:]
n = 30
if "--n" in args:
    i = args.index("--n"); n = int(args[i + 1]); del args[i:i + 2]
judge = "--judge" in args            # the same sample under the assignment's judge instead of its two checks
if judge:
    args.remove("--judge")
all_same = all_diff = 0
for a in args:
    st = ic.state(a)
    versions = [st["judge"]] if judge else st["checks"]
    what = "the judge" if judge else "both deciding checks"
    pieces = ic.student_pieces(a)
    chosen = random.Random(20261128).sample(sorted(pieces), min(n, len(pieces)))
    t0 = time.time()
    ic.run_many(a, [("quiet-" + name, src, kind, fault) for name, src, kind, fault in chosen], versions, heavy=judge)
    same = diff = 0
    lines = []
    for v in versions:
        for name, *_ in chosen:
            first = ic.load_summary(a, v, name)
            again = ic.load_summary(a, v, "quiet-" + name)
            if first is None or again is None:
                lines.append(f"{name} under {v}: a result is missing")
                continue
            d = [(q, first[q], again.get(q)) for q in first if first[q] != again.get(q)]
            same += len(first) - len(d); diff += len(d)
            if d:
                lines.append(f"{name} under {v}: " + "; ".join(f"{q}: {o} -> {x}" for q, o, x in d))
    print(f"{a}: {len(chosen)} student versions under {what} again in {round(time.time() - t0)} s; {same} verdicts the same, {diff} different", flush=True)
    for line in lines:
        print("   ", line, flush=True)
    ic.record(a, "check", "control-run", "operator", f"{len(chosen)} student versions, drawn with a fixed seed, run once more under {what} on a quiet machine, under names that begin quiet-: {same} verdicts the same as the main run, {diff} different", same=same, different=diff, pieces=len(chosen))
    all_same += same; all_diff += diff
print(f"all: {all_same} verdicts the same, {all_diff} different")
