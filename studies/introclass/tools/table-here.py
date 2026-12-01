#!/usr/bin/env python3
"""table-here.py ASSIGNMENT...: the study's measures again, with "really faulty" taken from what shows on this
machine: a student version is faulty here if it fails one of the benchmark's own tests when run here
(benchmark-here.py), or the judge refuses it. Not the measure fixed before the run; shown beside it."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location("table", os.path.join(HERE, "table.py"))
table = importlib.util.module_from_spec(spec)
spec.loader.exec_module(table)

print("| Assignment | Check | Faulty here, refused | Right here, refused | Faulty here, passed | In the record only: versions | of those, refused |")
print("| --- | --- | --- | --- | --- | --- | --- |")
tot = {}
for a in sys.argv[1:]:
    A = table.Assignment(a)
    here = json.load(open(os.path.join(A.root, "benchmark-here.json")))
    for who in table.FAMS + ("both",):
        c = dict(faulty=0, faulty_refused=0, right=0, right_refused=0, escapes=0, rec_only=0, rec_only_refused=0, apart=0)
        for key, h in here.items():
            name = "student-" + key
            v = A.student_verdict(who, name)
            j = A.judged(name)
            if v not in ("refused", "passed") or h["fails_here"] is None:
                c["apart"] += 1
                continue
            faulty = bool(h["fails_here"]) or j in ("refused", "not built")
            if faulty:
                c["faulty"] += 1; c["faulty_refused"] += v == "refused"; c["escapes"] += v == "passed"
            else:
                c["right"] += 1; c["right_refused"] += v == "refused"
                if h["fails_recorded"]:
                    c["rec_only"] += 1; c["rec_only_refused"] += v == "refused"
        label = {"claude": "Claude's", "gemini": "Gemini's", "both": "both together"}[who]
        print(f"| {a} | {label} | {table.share(c['faulty_refused'], c['faulty'])} | {table.share(c['right_refused'], c['right'])} | "
              f"{c['escapes']} | {c['rec_only']} | {c['rec_only_refused']} |" + (f" set apart {c['apart']}" if c["apart"] else ""))
        t = tot.setdefault(who, dict.fromkeys(c, 0))
        for k in c:
            t[k] += c[k]
for who, c in tot.items():
    label = {"claude": "Claude's", "gemini": "Gemini's", "both": "both together"}[who]
    print(f"| all six | {label} | {table.share(c['faulty_refused'], c['faulty'])} | {table.share(c['right_refused'], c['right'])} | {c['escapes']} | {c['rec_only']} | {c['rec_only_refused']} |")
