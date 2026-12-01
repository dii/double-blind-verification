#!/usr/bin/env python3
"""batch.py: run one version of a check, twice each, on many pieces of work, several at a time.

  batch.py COMPONENT CHECK_VERSION --jobs N SET...

COMPONENT is calendar or update; it sets the component's shape for the pilot's runner (pc-run.py).
Each SET names pieces to run, in one of these forms:

  work:FAMILY                     the handover of that family's producer (handovers/FAMILY-hN/work)
  wrong:FAMILY                    every wrong version that family's maker made
  planted:PLANTER:WORKFAMILY      every planted copy that planter made in that work
  wrong2:FAMILY, planted2:P:W     the same for a maker's second round (folders wrong2/ and planted2/)

A piece is named so that the pairing of who made it can be read off the name, for example
wrong-gemini-<name> or planted-claude-on-gemini-<name>. A piece already run under this version is
skipped. When all are done, the strength tool prints one table for each set of faulty work.
"""
import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.realpath(__file__))
PILOT = os.path.realpath(os.path.join(HERE, "..", "..", "first-trial", "tools"))
SHAPES = {
    "calendar": {"IVAE_TRIAL": "~/.local/state/ivae-trial-2c", "IVAE_REQ_PREFIX": "C", "IVAE_REQ_COUNT": "20",
                 "IVAE_BUILD": "none", "IVAE_PROGRAM": "occur", "IVAE_CHECK_TIMEOUT": "720"},
    "update": {"IVAE_TRIAL": "~/.local/state/ivae-trial-2a", "IVAE_REQ_PREFIX": "A", "IVAE_REQ_COUNT": "26",
               "IVAE_BUILD": "make pc HAL=.check-hal", "IVAE_PROGRAM": "build/pc/device", "IVAE_CHECK_HAL": "hal",
               "IVAE_CHECK_TIMEOUT": "1080"},
}


def pieces(root, spec, handover):
    parts = spec.split(":")
    if parts[0] == "work":
        fam = parts[1]
        return [(f"work-{fam}-h{handover}", os.path.join(root, "handovers", f"{fam}-h{handover}", "work"), "work", None)], None
    rnd = parts[0][-1] if parts[0][-1].isdigit() else ""
    kind0 = parts[0].rstrip("0123456789")
    if kind0 == "wrong":
        fam = parts[1]
        base = os.path.join(root, "seats", f"wrong-{fam}", "wrong" + rnd)
        prefix = f"wrong{rnd}-{fam}-"
    elif kind0 == "planted":
        planter, work = parts[1], parts[2]
        base = os.path.join(root, "seats", f"planter-{planter}-on-{work}", "planted" + rnd)
        prefix = f"planted{rnd}-{planter}-on-{work}-"
    else:
        sys.exit(f"batch: unknown set {spec}")
    out = []
    for n in sorted(os.listdir(base)):
        d = os.path.join(base, n)
        if os.path.isdir(d) and os.path.exists(os.path.join(d, "FAULT.md")):
            out.append((prefix + n, d, kind0, os.path.join(d, "FAULT.md")))
    return out, (prefix, os.path.join(base, "INDEX.md"), kind0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("component", choices=sorted(SHAPES))
    ap.add_argument("version")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--handover", default="1")
    ap.add_argument("sets", nargs="+")
    args = ap.parse_args()
    env = dict(os.environ)
    # a value already in the environment wins, so that one run can, for example, allow a longer check
    env.update({k: os.path.expanduser(v) for k, v in SHAPES[args.component].items() if k not in os.environ})
    root = env["IVAE_TRIAL"]
    todo, tables = [], []
    for spec in args.sets:
        p, t = pieces(root, spec, args.handover)
        todo += p
        if t:
            tables.append(t)
    done_dir = os.path.join(root, "results", args.version)
    todo = [x for x in todo if not os.path.exists(os.path.join(done_dir, x[0] + ".json"))]
    print(f"{len(todo)} pieces to run under {args.version}, {args.jobs} at a time", flush=True)

    def run(x):
        name, src, kind, fault = x
        cmd = ["python3", os.path.join(PILOT, "pc-run.py"), "subject", name, src, "--kind", kind, "--check", args.version]
        if fault:
            cmd += ["--fault", fault]
        p = subprocess.run(cmd, env=env, capture_output=True, text=True)
        return name, p.returncode, (p.stderr or "")[-300:]

    with ThreadPoolExecutor(args.jobs) as ex:
        for name, code, err in ex.map(run, todo):
            print(f"done {name} exit {code}" + (f": {err.strip()}" if code else ""), flush=True)
    for prefix, index, kind in tables:
        print(f"\n== {prefix}*", flush=True)
        subprocess.run(["python3", os.path.join(PILOT, "strength.py"), args.version, "--index", index,
                        "--kind", kind, "--prefix", prefix], env=env)


if __name__ == "__main__":
    main()
