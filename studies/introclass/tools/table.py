#!/usr/bin/env python3
"""table.py: the IntroClass study's measures, counted from the results, for each check and each pair.

  table.py ASSIGNMENT... [--json] [--detail]

For each assignment it reads the results ic.py left under ~/.local/state/ivae-trial-ic-<assignment>
and counts, for the Claude check alone, the Gemini check alone, and the two deciding together
(a piece is refused if either refuses it; it passes only if both pass it):

  shown strength   of the invented faults that can be counted, the share refused on a requirement the
                   fault was stated under; wrong versions and planted copies apart. A fault counts on a
                   requirement only where its starting point passes that requirement under the same check
                   (rule 3). Two runs that differ count as a miss, and are also counted apart.
  passes count     the requirements where rule 2 holds: at least six countable faults of each kind, and at
                   least three quarters of each kind refused.
  real catch       of the student versions that are really faulty, the share refused on any requirement.
  wrong refusals   of the student versions that are really right, the share refused.
  escapes          really faulty versions that are passed on every requirement.

A student version is really faulty if its metadata.json records a failed benchmark test, or the judge
refuses it; really right if neither. A version whose two runs differ under a check, and is refused
nowhere, is counted apart for that check (rule 1), as is one that would not build.

Nothing here opens a work, a check, a faulty piece or a student's program: it reads verdicts, the makers'
index lines (which requirement each fault was stated under) and the benchmark's pass and fail counts.
"""
import argparse
import json
import os
import re
import sys

STATE = os.path.expanduser("~/.local/state")
FAMS = ("claude", "gemini")


def root(a):
    return os.path.join(STATE, f"ivae-trial-ic-{a}")


def load(path):
    try:
        return json.load(open(path))
    except (OSError, ValueError):
        return None


def stated(index_path, reqs):
    """name -> the requirements its maker says it breaks (the form strength.py reads)."""
    out = {}
    if not os.path.exists(index_path):
        return out
    for line in open(index_path, errors="replace"):
        m = re.match(r"^\s*[-*|]\s*`?([A-Za-z0-9_.-]+)`?\s*[—|-]+\s*([^—|]*)", line)
        if m:
            rs = [r for r in re.findall(r"\b[A-Z][0-9]{1,2}\b", m.group(2)) if r in reqs]
            if rs:
                out[m.group(1)] = sorted(set(rs), key=reqs.index)
    return out


class Assignment:
    def __init__(self, a):
        self.a, self.root = a, root(a)
        self.state = load(os.path.join(self.root, "state.json")) or {}
        self.reqs = [f"Q{i}" for i in range(1, int(self.state.get("reqs", 0)) + 1)]
        self.checks = dict(zip(FAMS, self.state.get("checks") or []))
        self.judge = self.state.get("judge")
        self.cache = {}

    def summary(self, version, name):
        key = (version, name)
        if key not in self.cache:
            r = load(os.path.join(self.root, "results", version, name + ".json"))
            self.cache[key] = r["summary"] if r else None
        return self.cache[key]

    def verdict(self, who, name, req):
        """'refuse', 'pass', 'unsteady', 'none' for one check ('claude', 'gemini') or the two together ('both')."""
        if who != "both":
            s = self.summary(self.checks[who], name)
            v = (s or {}).get(req, "none")
            return {"refuse": "refuse", "pass": "pass", "pass (partial)": "pass", "does not repeat": "unsteady"}.get(v, "none")
        vs = [self.verdict(f, name, req) for f in FAMS]
        if "refuse" in vs:
            return "refuse"
        if "unsteady" in vs:
            return "unsteady"
        return "pass" if vs == ["pass", "pass"] else "none"

    def base_ok(self, who, base, req):
        if who != "both":
            return (self.summary(self.checks[who], base) or {}).get(req) == "pass"
        return all(self.base_ok(f, base, req) for f in FAMS)

    def faulty_sets(self):
        """(kind, maker family, result-name prefix, index path, base result name)"""
        s = os.path.join(self.root, "seats")
        out = []
        for fam in FAMS:
            out.append(("wrong", fam, f"wrong-{fam}-", os.path.join(s, f"wrong-{fam}", "wrong", "INDEX.md"), f"base-wrong-{fam}"))
            for work in FAMS:
                h = (self.state.get("planted_on") or {}).get(work) or self.state.get(f"handover_{work}")
                out.append(("planted", fam, f"planted-{fam}-on-{work}-",
                            os.path.join(s, f"planter-{fam}-on-{work}", "planted", "INDEX.md"), f"work-{work}-h{h}"))
        return out

    def strength(self, who):
        """req -> kind -> {'refused','missed','unsteady','no proof','base refused'}, and the same by maker family."""
        cells = {r: {k: {"refused": 0, "missed": 0, "unsteady": 0, "no proof": 0, "base refused": 0} for k in ("wrong", "planted")}
                 for r in self.reqs}
        by_maker = {(k, f): {"refused": 0, "countable": 0} for k in ("wrong", "planted") for f in FAMS}
        pieces = {"wrong": 0, "planted": 0}
        for kind, fam, prefix, index, base in self.faulty_sets():
            for name, rs in stated(index, self.reqs).items():
                if name.startswith("already-"):
                    continue
                pieces[kind] += 1
                for r in rs:
                    if not self.base_ok(who, base, r):
                        cells[r][kind]["base refused"] += 1
                        continue
                    v = self.verdict(who, prefix + name, r)
                    key = {"refuse": "refused", "pass": "missed", "unsteady": "unsteady"}.get(v, "no proof")
                    cells[r][kind][key] += 1
                    if key != "no proof":
                        by_maker[(kind, fam)]["countable"] += 1
                        by_maker[(kind, fam)]["refused"] += key == "refused"
        return cells, by_maker, pieces

    def counts_where(self, cells):
        """The requirements where a pass counts under rule 2."""
        ok = []
        for r in self.reqs:
            good = True
            for kind in ("wrong", "planted"):
                c = cells[r][kind]
                n = c["refused"] + c["missed"] + c["unsteady"]
                good = good and n >= 6 and c["refused"] * 4 >= n * 3
            if good:
                ok.append(r)
        return ok

    def students(self):
        d = os.path.join(self.root, "students")
        out = []
        for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            m = load(os.path.join(self.root, "students-meta", name + ".json")) or {}
            failed = sum(len(v) if isinstance(v, list) else int(v or 0)
                         for box in ("blackbox", "whitebox") for v in [(m.get(box) or {}).get("fail", 0)])
            out.append(("student-" + name, failed, bool(m.get("nondeterministic"))))
        return out

    def student_verdict(self, who, name):
        """'refused', 'passed', 'unsteady', 'not built', 'no result' for a whole version."""
        if who != "both":
            s = self.summary(self.checks[who], name)
            if s is None:
                return "no result"
            vals = [s.get(r, "none") for r in self.reqs]
            if "refuse" in vals:
                return "refused"
            if all(v == "not built" for v in vals):
                return "not built"
            if "does not repeat" in vals:
                return "unsteady"
            return "passed" if any(v.startswith("pass") for v in vals) else "no result"
        vs = [self.student_verdict(f, name) for f in FAMS]
        for want in ("refused", "not built", "no result", "unsteady"):
            if want in vs:
                return want
        return "passed"

    def judged(self, name):
        if not self.judge:
            return None
        s = self.summary(self.judge, name)
        if s is None:
            return None
        vals = list(s.values())
        return "refused" if "refuse" in vals else ("unsteady" if "does not repeat" in vals else
                                                    ("not built" if all(v == "not built" for v in vals) else "passed"))

    def real(self, who):
        st = self.students()
        out = {"faulty": 0, "faulty_refused": 0, "right": 0, "right_refused": 0, "escapes": 0, "escapes_judge_only": 0,
               "unsteady": 0, "not_built": 0, "no_result": 0, "faulty_by_tests": 0, "faulty_by_judge_only": 0, "versions": len(st),
               "judge_unsteady": 0}
        for name, failed, _ in st:
            j = self.judged(name)
            if j == "unsteady":
                out["judge_unsteady"] += 1
            faulty = failed > 0 or j in ("refused", "not built")
            v = self.student_verdict(who, name)
            if v in ("unsteady", "no result"):
                out["unsteady" if v == "unsteady" else "no_result"] += 1
                continue
            if v == "not built":
                out["not_built"] += 1
                continue
            if faulty:
                out["faulty"] += 1
                out["faulty_by_tests"] += failed > 0
                out["faulty_by_judge_only"] += failed == 0
                out["faulty_refused"] += v == "refused"
                out["escapes"] += v == "passed"
                out["escapes_judge_only"] += v == "passed" and failed == 0
            else:
                out["right"] += 1
                out["right_refused"] += v == "refused"
        return out

    def builder_model(self, fam):
        """The models the record names for this family's check builder, in order."""
        models = []
        try:
            for line in open(os.path.join(self.root, "record", "rest.jsonl")):
                e = json.loads(line)
                f = e.get("fields") or e
                if e.get("kind") == "seat-started" and f.get("seat") == f"check-{fam}" and f.get("model") not in models:
                    models.append(f.get("model"))
        except (OSError, ValueError):
            pass
        return models


def share(x, n):
    return f"{x}/{n}" + (f" ({round(100 * x / n)}%)" if n else "")


def rows_for(a):
    A = Assignment(a)
    if len(A.checks) < 2:
        return A, []
    rows = []
    for who in FAMS + ("both",):
        cells, by_maker, pieces = A.strength(who)
        tot = {k: {"refused": sum(cells[r][k]["refused"] for r in A.reqs),
                   "countable": sum(cells[r][k]["refused"] + cells[r][k]["missed"] + cells[r][k]["unsteady"] for r in A.reqs),
                   "unsteady": sum(cells[r][k]["unsteady"] for r in A.reqs),
                   "base refused": sum(cells[r][k]["base refused"] for r in A.reqs),
                   "no proof": sum(cells[r][k]["no proof"] for r in A.reqs)} for k in ("wrong", "planted")}
        n = tot["wrong"]["countable"] + tot["planted"]["countable"]
        x = tot["wrong"]["refused"] + tot["planted"]["refused"]
        rows.append({"assignment": a, "check": who, "version": A.checks.get(who, "both"),
                     "models": A.builder_model(who) if who != "both" else [], "reqs": len(A.reqs), "pieces": pieces,
                     "strength": tot, "strength_all": (x / n) if n else None, "counts_on": A.counts_where(cells),
                     "by_maker": {f"{k} by {f}": v for (k, f), v in by_maker.items()}, "cells": cells, "real": A.real(who)})
    return A, rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("assignments", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--detail", action="store_true")
    args = ap.parse_args()
    rows = []
    for a in args.assignments:
        A, rs = rows_for(a)
        if not rs:
            print(f"{a}: no pair of checks taken in yet", file=sys.stderr)
        rows += rs
    if args.json:
        json.dump(rows, sys.stdout, indent=1)
        return
    rows.sort(key=lambda r: (-1 if r["strength_all"] is None else r["strength_all"]))
    print("| Assignment | Check | Wrong versions refused | Planted copies refused | Passes count on | Real catch | Wrong refusals | Escapes | Set apart |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        s, real = r["strength"], r["real"]
        who = {"claude": "Claude's", "gemini": "Gemini's", "both": "both together"}[r["check"]]
        apart = ", ".join(f"{real[k]} {label}" for k, label in (("unsteady", "runs differ"), ("not_built", "not built"), ("no_result", "no result")) if real[k])
        print(f"| {r['assignment']} | {who} | {share(s['wrong']['refused'], s['wrong']['countable'])} | "
              f"{share(s['planted']['refused'], s['planted']['countable'])} | {len(r['counts_on'])} of {r['reqs']} | "
              f"{share(real['faulty_refused'], real['faulty'])} | {share(real['right_refused'], real['right'])} | "
              f"{real['escapes']} | {apart or 'none'} |")
    if args.detail:
        for r in rows:
            print(f"\n{r['assignment']}, {r['check']} ({r['version']}; models that ran its builder's seat: {', '.join(r['models']) or 'both'}): "
                  f"{r['pieces']['wrong']} wrong versions and {r['pieces']['planted']} planted copies in the indexes")
            for k, v in r["by_maker"].items():
                print(f"   {k}: {share(v['refused'], v['countable'])}")
            for q, c in r["cells"].items():
                print(f"   {q}: wrong {c['wrong']}  planted {c['planted']}" + ("   <- a pass counts" if q in r["counts_on"] else ""))
            real = r["real"]
            print(f"   students: {real['versions']} versions; really faulty {real['faulty']} ({real['faulty_by_tests']} by the benchmark's tests, "
                  f"{real['faulty_by_judge_only']} by the judge alone); really right {real['right']}; escapes {real['escapes']} "
                  f"({real['escapes_judge_only']} of them faulty by the judge alone); judge's two runs differed on {real['judge_unsteady']}")


if __name__ == "__main__":
    main()
