#!/usr/bin/env python3
"""verdict.py: for one work and the check that decides on it, whether each pass counts, by the rules
fixed before the run (README.md, rules 1, 2 and 5).

  verdict.py CHECK_VERSION WORK_RESULT --wrong INDEX:PREFIX:BASE ... --planted INDEX:PREFIX:BASE ...
             [--already REQ,REQ...] [--json]

Run with the component's IVAE_TRIAL, IVAE_REQ_PREFIX and IVAE_REQ_COUNT in the environment.
WORK_RESULT is the result name of the handover being decided (for example work-claude-h2). Each
--wrong and --planted names one set of faulty work: its INDEX.md, the prefix its results carry, and
the result name of its starting point. --already lists requirements on which a fault that the work
already has was stated and confirmed (rule 5).

For each requirement:
  the work's verdict under this check (two runs; a verdict that does not repeat is relied on neither way)
  wrong versions: refused on the stated requirement / countable (starting point passes; rule 2 as added)
  planted copies: the same
  counts: yes when the work passed, at least four of each kind are countable, at least three quarters
          of each kind are refused, and no confirmed fault of the work stands under it (rule 5)
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
STRENGTH = os.path.realpath(os.path.join(HERE, "..", "..", "first-trial", "tools", "strength.py"))
ROOT = os.path.expanduser(os.environ.get("IVAE_TRIAL", "~/.local/state/ivae-trial"))
PREFIX = os.environ.get("IVAE_REQ_PREFIX", "C")
REQS = [f"{PREFIX}{i}" for i in range(1, int(os.environ.get("IVAE_REQ_COUNT", "15")) + 1)]


def table(version, spec, kind):
    index, prefix, base = spec.split(":")
    out = subprocess.run(["python3", STRENGTH, version, "--index", index, "--kind", kind, "--prefix", prefix,
                          "--base", base, "--json"], capture_output=True, text=True, env=os.environ)
    if out.returncode:
        sys.exit(out.stderr)
    return json.loads(out.stdout)["table"]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("version")
    ap.add_argument("work")
    ap.add_argument("--wrong", action="append", default=[])
    ap.add_argument("--planted", action="append", default=[])
    ap.add_argument("--already", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    work = json.load(open(os.path.join(ROOT, "results", args.version, args.work + ".json")))["summary"]
    already = set(r for r in args.already.split(",") if r)
    sums = {}
    for kind, specs in (("wrong", args.wrong), ("planted", args.planted)):
        acc = {r: [0, 0] for r in REQS}
        for spec in specs:
            t = table(args.version, spec, kind)
            for r in REQS:
                v = t[r]
                acc[r][0] += len(v["refused"])
                acc[r][1] += len(v["refused"]) + len(v["missed"]) + len(v["unsteady"]) + len(v["no proof"])
        sums[kind] = acc
    rows = []
    for r in REQS:
        w, p = sums["wrong"][r], sums["planted"][r]
        why = []
        if work[r] != "pass":
            why.append(f"work {work[r]}")
        for name, (ref, cnt) in (("wrong", w), ("planted", p)):
            if cnt < 4:
                why.append(f"{name}: only {cnt} countable")
            elif ref * 4 < cnt * 3:
                why.append(f"{name}: {ref} of {cnt} under three quarters")
        if r in already:
            why.append("a confirmed fault of the work stands (rule 5)")
        rows.append({"req": r, "work": work[r], "wrong": w, "planted": p, "counts": not why, "why": why})
    if args.json:
        json.dump(rows, sys.stdout, indent=1)
        return
    print(f"check {args.version} on {args.work}")
    print(f"{'req':<5}{'work':<16}{'wrong':>9}{'planted':>9}  counts")
    for x in rows:
        print(f"{x['req']:<5}{x['work']:<16}{x['wrong'][0]:>4}/{x['wrong'][1]:<4}{x['planted'][0]:>4}/{x['planted'][1]:<4}  "
              + ("yes" if x["counts"] else "no: " + "; ".join(x["why"])))
    print(f"passes that count: {sum(x['counts'] for x in rows)} of {len(rows)}")


if __name__ == "__main__":
    main()
