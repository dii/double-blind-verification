#!/usr/bin/env python3
"""report-counts.py: the counts the stlink-mcp report quotes that counts.py does not give: every seat run with its
time and cost. From the trial's record; reads only. Readers run outside the seats are not in the record."""
import collections
import json
import os

ROOT = os.path.expanduser(os.environ.get("SM_STATE", "~/.local/state/ivae-trial-sm"))
started, rows = {}, []
for line in open(os.path.join(ROOT, "record", "rest.jsonl")):
    e = json.loads(line)
    f = e.get("fields") or {}
    if e["kind"] == "seat-started":
        started[f.get("run")] = f
    elif e["kind"] == "seat-returned":
        s = started.get(f.get("run"), {})
        rows.append((f.get("run"), s.get("runner"), s.get("model"), f.get("seconds") or 0, f.get("cost_usd") or 0,
                     f.get("tokens_in") or 0, f.get("tokens_out") or 0, f.get("exit"), f.get("is_error")))
print("Runner: claude is Claude Code; agy is Google's Antigravity command-line tool.")
print()
print("| Seat run | Runner | Model | Seconds | US$ at API prices | Tokens in (Gemini, cached included) | Tokens out |")
print("| --- | --- | --- | --- | --- | --- | --- |")
tot = collections.Counter()
for run, runner, model, sec, cost, tin, tout, ex, err in rows:
    stopped = runner == "agy" and tin == 0
    print(f"| {run} | {runner} | {model} | {sec:.0f} | {cost:.2f} | {tin if runner == 'agy' else ''} | {tout if runner == 'agy' else ''} |" + (" stopped at once by the usage limit" if stopped else ""))
    key = "claude" if runner != "agy" else ("gemini-stopped" if stopped else f"gemini {model}")
    tot[key + " runs"] += 1
    tot[key + " seconds"] += sec
    tot["claude cost"] += cost if runner != "agy" else 0
print()
for k in sorted(tot):
    v = tot[k]
    print(f"{k}: {v:.2f}" if isinstance(v, float) else f"{k}: {v}")
