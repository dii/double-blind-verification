#!/usr/bin/env python3
"""report-counts.py: the counts the IntroClass report quotes that the other scripts do not give: seat runs, what they
cost, how long they took, the rulings on readings, and the record's own entries on incidents. From the six records."""
import collections
import glob
import json
import os

STATE = os.path.expanduser("~/.local/state")
A = ("checksum", "digits", "grade", "median", "smallest", "syllables")
tot = collections.Counter(); cost = collections.Counter(); tok = collections.defaultdict(collections.Counter)
print("| Assignment | Requirements | Claude seat runs | Cost at API prices (US$) | Gemini seat runs | Points ruled on | Builders disagreed | Wrong versions | Planted copies | Student versions |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for a in A:
    root = os.path.join(STATE, f"ivae-trial-ic-{a}")
    st = json.load(open(os.path.join(root, "state.json")))
    started = {}; c_runs = g_runs = 0; c_cost = 0.0; rul = {}
    for line in open(os.path.join(root, "record", "rest.jsonl")):
        e = json.loads(line); f = e.get("fields") or {}
        if e["kind"] == "seat-started":
            started[f.get("run")] = f
        elif e["kind"] == "seat-returned":
            s = started.get(f.get("run"), {})
            if s.get("runner") == "agy":
                if (f.get("tokens_in") or 0) > 0:
                    g_runs += 1
                    tok[s.get("model")]["runs"] += 1; tok[s.get("model")]["in"] += f.get("tokens_in") or 0; tok[s.get("model")]["out"] += f.get("tokens_out") or 0
                    tok[s.get("model")]["seconds"] += f.get("seconds") or 0
                else:
                    tot["gemini runs stopped at once"] += 1
            else:
                c_runs += 1; c_cost += f.get("cost_usd") or 0
                cost[s.get("model")] += f.get("cost_usd") or 0; tot[f"claude runs on {s.get('model')}"] += 1
                tot["claude seconds"] += f.get("seconds") or 0
        elif e["kind"] == "rulings":
            rul = f
    wrong = sum(len([d for d in glob.glob(os.path.join(root, "seats", f"wrong-{fam}", "wrong", "*")) if os.path.isdir(d)]) for fam in ("claude", "gemini"))
    planted = sum(len([d for d in glob.glob(os.path.join(root, "seats", f"planter-{p}-on-{w}", "planted", "*")) if os.path.isdir(d) and not os.path.basename(d).startswith("already-")])
                  for p in ("claude", "gemini") for w in ("claude", "gemini"))
    students = len(os.listdir(os.path.join(root, "students")))
    print(f"| {a} | {st['reqs']} | {c_runs} | {c_cost:.2f} | {g_runs} | {rul.get('points', '?')} | {rul.get('disagreed', '?')} | {wrong} | {planted} | {students} |")
    tot["claude runs"] += c_runs; tot["gemini runs"] += g_runs; tot["cost"] += c_cost; tot["wrong"] += wrong; tot["planted"] += planted; tot["students"] += students
print(f"| all six | | {tot['claude runs']} | {tot['cost']:.2f} | {tot['gemini runs']} | | | {tot['wrong']} | {tot['planted']} | {tot['students']} |")
print()
print("Claude seat runs by model:", {k: v for k, v in tot.items() if k.startswith("claude runs on")}, "; cost by model (US$ at API prices):", {k: round(v, 2) for k, v in cost.items()},
      "; seat time", round(tot["claude seconds"] / 3600, 1), "hours")
for m, c in sorted(tok.items()):
    print(f"Gemini {m}: {c['runs']} runs, {c['in'] / 1e6:.1f} million tokens in (cached included), {c['out'] / 1e6:.2f} million out, {c['seconds'] / 3600:.1f} hours of run time")
print("Gemini runs stopped at once:", tot["gemini runs stopped at once"])
