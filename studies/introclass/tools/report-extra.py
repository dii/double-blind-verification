#!/usr/bin/env python3
"""report-extra.py: counts the report quotes that no other script prints."""
import importlib.util, json, os, re
HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location("table", os.path.join(HERE, "table.py"))
table = importlib.util.module_from_spec(spec); spec.loader.exec_module(table)
A = ("checksum", "digits", "grade", "median", "smallest", "syllables")
# 1. the escapes' recorded outputs, by the benchmark's own rule
lines = [l for l in open(os.path.join(HERE, "..", "results", "escapes.txt")) if "recorded right:" in l]
rec_right = sum(1 for l in lines if "recorded right: [True" in l); rec_wrong = sum(1 for l in lines if "recorded right: [False" in l)
print(f"failed tests among the versions both checks pass: {len(lines)}; the recorded output is right by the benchmark's rule on {rec_right}, wrong on {rec_wrong}; right here on {sum(1 for l in lines if 'right here: True' in l)}")
# 2. faulty here: by a benchmark test here, or by the judge alone; 3. where the two checks differ on a student version
tot_tests = tot_judge_only = 0; differ = []; stated = {}
for a in A:
    T = table.Assignment(a)
    here = json.load(open(os.path.join(T.root, "benchmark-here.json")))
    by_tests = judge_only = both_refuse_judge_only = 0
    for key, h in here.items():
        name = "student-" + key
        j = T.judged(name)
        if h["fails_here"]:
            by_tests += 1
        elif j == "refused":
            judge_only += 1
            both_refuse_judge_only += T.student_verdict("both", name) == "refused"
        c, g = T.student_verdict("claude", name), T.student_verdict("gemini", name)
        if c != g:
            differ.append((a, name, c, g, j))
    print(f"{a}: fail a benchmark test here {by_tests}; pass them all and refused by the judge {judge_only} (refused by the checks together: {both_refuse_judge_only})")
    tot_tests += by_tests; tot_judge_only += judge_only
    stated[a] = T.state.get("stated_already")
print(f"all six: fail a benchmark test here {tot_tests}; judge alone {tot_judge_only}; together {tot_tests + tot_judge_only}")
print("student versions on which the two checks' verdicts differ:", differ)
print("faults a planter stated that a work already has, per assignment:", stated)

# 5. shown strength by the family that made the faults, the two checks deciding together; runs that differed
import collections, glob
STATE = os.path.expanduser("~/.local/state")
by = collections.Counter(); unsteady = 0; noproof = 0
for a in A:
    T = table.Assignment(a)
    cells, by_maker, pieces = T.strength("both")
    for (kind, fam), v in by_maker.items():
        by[(kind, fam, "refused")] += v["refused"]; by[(kind, fam, "countable")] += v["countable"]
    for who in ("claude", "gemini", "both"):
        c2, _, _ = T.strength(who)
        for q in c2:
            for kind in ("wrong", "planted"):
                if who != "both":
                    unsteady += c2[q][kind]["unsteady"]; noproof += c2[q][kind]["no proof"]
for kind in ("wrong", "planted"):
    for fam in ("claude", "gemini"):
        print(f"both checks together, {kind} pieces made by the {fam} family: {by[(kind, fam, 'refused')]} of {by[(kind, fam, 'countable')]} refused on the stated requirement")
print(f"invented faults, under the two single checks: verdicts whose two runs differed {unsteady}; with no verdict or not built {noproof}")

# 6. from the six records: rulings, what was sent to producers, results set aside, controls; from the logs: known-good checks
sent = collections.Counter(); aside = 0; controls = []; rul = {}; gem = {}; times = {}
for a in A:
    root = os.path.join(STATE, f"ivae-trial-ic-{a}")
    started = {}
    for part in ("rest", "check", "sent"):
        p = os.path.join(root, "record", part + ".jsonl")
        if not os.path.exists(p):
            continue
        for line in open(p):
            e = json.loads(line); f = e.get("fields") or {}
            if e["kind"] == "refusal":
                sent["to a producer" if (f.get("piece") or "").startswith("work-") else "to a maker, on its base"] += 1
            if e["kind"] == "results-set-aside":
                aside += int(f.get("set_aside") or 0)
            if e["kind"] == "control-run":
                controls.append((a, e["text"][:70], f.get("same"), f.get("different")))
            if e["kind"] == "rulings":
                rul[a] = (f.get("points"), f.get("disagreed"), f.get("overruled"))
            if e["kind"] == "seat-started" and f.get("seat") == "check-gemini":
                started[f.get("run")] = f.get("model")
            if e["kind"] == "seat-returned" and f.get("seat") == "check-gemini" and (f.get("tokens_in") or 0) > 0:
                gem.setdefault(a, []).append(started.get(f.get("run")))
    st = json.load(open(os.path.join(root, "state.json")))
    times[a] = (st.get("handover_claude"), st.get("handover_gemini"))
print("refusals written for sending:", dict(sent), "; handovers per producer (Claude, Gemini):", times)
print("rulings per assignment (points, builders disagreed, readings overruled whether agreed or not):", rul)
print("models that ran each Gemini check builder's seat (runs that used tokens):", gem)
print("results kept aside after the load incident of 27 November:", aside)
for c in controls:
    print("control in the record:", c)
logs = os.path.join(STATE, "ivae-ic-logs")
canary = collections.Counter(); suspect = 0
for f in ("five.log", "checksum.log"):
    for line in open(os.path.join(logs, f)):
        m = re.search(r"\[(\w+)\] canary after (\w+): every program", line)
        if m:
            canary[(m.group(1), m.group(2))] += 1
        suspect += "LOAD SUSPECT" in line
print("known-good programs run again and all still passing, by assignment and step (count of times):", dict(sorted(canary.items())), "; times one did not pass:", suspect)
first = open(os.path.join(logs, "checksum.log")).readline()[:8]
last = [l[:8] for l in open(os.path.join(logs, "five.log")) if "all steps done" in l][-1]
print("first log line of the run (27 November):", first, "; last 'all steps done' (28 November):", last)

# 7. the rulings, point by point: how often every builder had read a point the same way and the ruling still went against that reading
tot = collections.Counter()
for a in A:
    text = open(os.path.join(STATE, f"ivae-trial-ic-{a}", "seats", "holder", "rulings.md")).read()
    c = collections.Counter()
    for sec in re.split(r"^## ", text, flags=re.M)[1:]:
        agreed = re.search(r"Builders agreed:\s*(yes|no)", sec)
        over = re.search(r"reading overruled:\s*(yes|no)", sec)
        if not agreed or not over:
            c["not in the form"] += 1
            continue
        c["points"] += 1
        c["agreed" if agreed.group(1) == "yes" else "disagreed"] += 1
        if agreed.group(1) == "yes" and over.group(1) == "yes":
            c["agreed, and overruled"] += 1
        if agreed.group(1) == "no" and over.group(1) == "yes":
            c["disagreed, a reading overruled"] += 1
    print(f"rulings, {a}:", dict(c))
    tot.update(c)
print("rulings, all six:", dict(tot))

