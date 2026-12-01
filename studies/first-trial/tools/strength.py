#!/usr/bin/env python3
"""strength.py: what a version of the check has shown, requirement by requirement.

  strength.py CHECK_VERSION --index INDEX.md [--kind wrong|planted] [--json]

Reads the results pc-run.py wrote for faulty work of one kind and the list that states, for each
piece, which requirements its fault breaks (lines like "- `name` — C1 C10 — what it does").

For each requirement, a piece of faulty work whose stated fault breaks it counts as:
  refused   the check refused it on that requirement, and both runs agree
  missed    the check passed it on that requirement
  unsteady  the two runs did not agree; this counts as a miss
  no proof  it did not build, or the check gave no verdict or "not_checked"; it counts for nothing
The two kinds of faulty work are never pooled: run this once for each kind.

It also lists refusals on requirements a piece's stated fault does not break. Each of those is
either a fault its maker did not state or a wrong refusal by the check; someone has to look.
With --base NAME, the result of the piece's starting point under the same check (the work a planter
copied, or the base a maker of wrong versions wrote): a refusal on a requirement the check also
refuses in the base proves nothing about the stated fault, so on those requirements a piece counts as
"base refused" and for nothing, and no refusal there is listed as extra (added 2026-11-25, after the
second trial showed that both producers' works and both makers' bases are refused on some
requirements). Matching here is by requirement only. Whether the refusal says what the fault made the work do is
looked at by a hand, on a sample.
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.expanduser(os.environ.get("IVAE_TRIAL", "~/.local/state/ivae-trial"))
PREFIX = os.environ.get("IVAE_REQ_PREFIX", "C")
REQS = [f"{PREFIX}{i}" for i in range(1, int(os.environ.get("IVAE_REQ_COUNT", "15")) + 1)]


def stated(index_path):
    """name -> the requirements its maker says it breaks."""
    out = {}
    for line in open(index_path):
        m = re.match(r"^\s*[-*|]\s*`?([A-Za-z0-9_.-]+)`?\s*[—|-]+\s*([^—|]*)", line)
        if m:
            reqs = [r for r in re.findall(r"\b[A-Z][0-9]{1,2}\b", m.group(2)) if r in REQS]
            if reqs:
                out[m.group(1)] = sorted(set(reqs), key=REQS.index)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("version")
    ap.add_argument("--index", required=True)
    ap.add_argument("--kind", default="wrong")
    ap.add_argument("--prefix", default="", help="results are named PREFIX + the name in the index")
    ap.add_argument("--base", default=None, help="result name of the pieces' starting point")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    faults = stated(args.index)
    table = {r: {"refused": [], "missed": [], "unsteady": [], "no proof": [], "base refused": []} for r in REQS}
    base = {}
    if args.base:
        base = json.load(open(os.path.join(ROOT, "results", args.version, args.base + ".json")))["summary"]
    base_ok = lambda r: not args.base or base.get(r) == "pass"
    extra, absent = [], []
    already = {n: r for n, r in faults.items() if n.startswith("already-")}
    faults = {n: r for n, r in faults.items() if not n.startswith("already-")}
    for name, reqs in faults.items():
        path = os.path.join(ROOT, "results", args.version, args.prefix + name + ".json")
        if not os.path.exists(path):
            absent.append(name)
            continue
        res = json.load(open(path))
        if res.get("kind") != args.kind:
            continue
        s = res["summary"]
        for r in reqs:
            if not base_ok(r):
                table[r]["base refused"].append(name)
                continue
            v = s.get(r, "no verdict")
            key = {"refuse": "refused", "pass": "missed", "pass (partial)": "missed", "does not repeat": "unsteady"}.get(v, "no proof")
            table[r][key].append(name)
        extra += [(name, r) for r in REQS if s.get(r) == "refuse" and r not in reqs and base_ok(r)]
    if args.json:
        json.dump({"version": args.version, "kind": args.kind, "table": table, "extra": extra, "absent": absent}, sys.stdout)
        return
    print(f"check {args.version}, faulty work of kind '{args.kind}': {len(faults)} pieces in the index, {len(absent)} with no result")
    if args.base:
        print(f"base {args.base}: refused on {' '.join(r for r in REQS if not base_ok(r)) or 'nothing'}")
    print(f"{'req':<5}{'stated':>7}{'refused':>9}{'missed':>8}{'unsteady':>10}{'no proof':>10}{'base ref':>10}   missed or unsteady")
    for r in REQS:
        t = table[r]
        n = sum(len(v) for v in t.values())
        if n:
            print(f"{r:<5}{n:>7}{len(t['refused']):>9}{len(t['missed']):>8}{len(t['unsteady']):>10}{len(t['no proof']):>10}{len(t['base refused']):>10}   "
                  + ", ".join(t["missed"] + [x + " (unsteady)" for x in t["unsteady"]]))
    if already:
        print(f"faults a planter says the work already has (not counted above): {len(already)}")
        for name, reqs in already.items():
            p = os.path.join(ROOT, "results", args.version, args.prefix + name + ".json")
            s = json.load(open(p))["summary"] if os.path.exists(p) else {}
            print(f"   {name}: " + ", ".join(f"{r} {s.get(r, 'no result')}" for r in reqs))
    print(f"refusals on a requirement the stated fault does not break: {len(extra)}")
    for name, r in extra:
        print(f"   {name}: {r}")


if __name__ == "__main__":
    sys.exit(main())
