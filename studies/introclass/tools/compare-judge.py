#!/usr/bin/env python3
"""compare-judge.py ASSIGNMENT...: compare the judge's verdicts made two ways, piece by piece and requirement by
requirement: with a sandbox for every program start (kept in results/<judge>/boxed-*/) and with the built program
started directly (results/<judge>/). Reads verdicts only. Prints counts, and each piece that differs."""
import glob
import json
import os
import sys

STATE = os.path.expanduser("~/.local/state")
total_same = total_diff = total_pieces = 0
for a in sys.argv[1:]:
    root = os.path.join(STATE, f"ivae-trial-ic-{a}")
    j = json.load(open(os.path.join(root, "state.json")))["judge"]
    old = {}
    for d in sorted(glob.glob(os.path.join(root, "results", j, "boxed-*"))):
        for f in glob.glob(os.path.join(d, "*.json")):
            name = os.path.basename(f)[:-5]
            if name.startswith(("canary-", "nobox-", "reference-alone")):
                continue
            r = json.load(open(f))
            if r["runs"] and all(run["exit"] == 0 for run in r["runs"]):
                old[name] = r["summary"]
    same = diff = pieces = 0
    differing = []
    for name, s_old in sorted(old.items()):
        p = os.path.join(root, "results", j, name + ".json")
        if not os.path.exists(p):
            continue
        s_new = json.load(open(p))["summary"]
        pieces += 1
        d = [(q, s_old[q], s_new.get(q)) for q in s_old if s_old[q] != s_new.get(q)]
        same += len(s_old) - len(d)
        diff += len(d)
        if d:
            differing.append((name, d))
    print(f"{a}: {pieces} pieces judged both ways; {same} verdicts the same, {diff} different, on {len(differing)} pieces")
    for name, d in differing[:40]:
        print("   ", name, "; ".join(f"{q}: {o} -> {n}" for q, o, n in d))
    total_same += same; total_diff += diff; total_pieces += pieces
print(f"all: {total_pieces} pieces; {total_same} verdicts the same, {total_diff} different")
