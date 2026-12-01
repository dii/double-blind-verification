#!/usr/bin/env python3
"""benchmark-here.py ASSIGNMENT...: run every one of the benchmark's own tests on every student version, on this
machine, built and run as the checks build and run it, and judge each output by the benchmark's own rule.

The benchmark's metadata says which tests each version failed when its authors ran it, years ago, on their
machine and compiler. Some of those failures do not show here: a program that reads a variable it never set can
print a wrong answer on one machine and a right one on another. This writes, for each version, the tests it fails
here, beside the tests the metadata lists, to <assignment's folder>/benchmark-here.json. Not part of the plan
fixed before the run: added on 28 November after the tables showed versions that the benchmark calls faulty and
that both checks and the judge pass. It prints counts only."""
import glob
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location("ic", os.path.join(HERE, "ic.py"))
ic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ic)
BOX = os.path.join(ic.PILOT, "subject-box")


def rule(a):
    ns = {}
    exec(compile(open(os.path.join(ic.root(a), "inputs", "compare.py")).read(), "compare.py", "exec"), ns)
    f = ns[f"check_{a}"]
    def right(out, truth, inp):
        try:
            return bool(f(None, out, truth, inp))
        except Exception:
            return False
    return right


def one(a, key, tests, right):
    d = os.path.join(ic.root(a), "seats", "runner", "benchmark-here", key)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    shutil.copy2(os.path.join(ic.root(a), "students", key, "prog.c"), os.path.join(d, "prog.c"))
    subprocess.run([BOX, d, "--"] + ic.BUILD.split(), capture_output=True, text=True, timeout=120)
    if not os.path.exists(os.path.join(d, "prog")):
        return key, None
    fails = []
    for box, t, inp, truth in tests:
        try:
            p = subprocess.run([BOX, d, "--", "setarch", "x86_64", "-R", os.path.join(d, "prog")], input=inp,
                               capture_output=True, text=True, timeout=5, errors="replace")
            out = p.stdout
        except subprocess.TimeoutExpired:
            out = ""
        if not right(out, truth, inp):
            fails.append(f"{box}/{t}")
    return key, fails


for a in sys.argv[1:]:
    right = rule(a)
    tests = []
    for box in ("blackbox", "whitebox"):
        for f in sorted(glob.glob(os.path.join(ic.BENCH, a, "tests", box, "*.in")), key=lambda p: int(os.path.basename(p)[:-3])):
            t = os.path.basename(f)[:-3]
            tests.append((box, t, open(f, errors="replace").read(), open(f[:-3] + ".out", errors="replace").read()))
    keys = sorted(os.listdir(os.path.join(ic.root(a), "students")))
    with ThreadPoolExecutor(6) as ex:
        res = dict(ex.map(lambda k: one(a, k, tests, right), keys))
    out = {}
    for k in keys:
        m = json.load(open(os.path.join(ic.root(a), "students-meta", k + ".json")))
        rec = [f"{box}/{t}" for box in ("blackbox", "whitebox") for t in ((m.get(box) or {}).get("fail") or [])]
        out[k] = {"fails_here": res[k], "fails_recorded": rec}
    json.dump(out, open(os.path.join(ic.root(a), "benchmark-here.json"), "w"), indent=0)
    built = [k for k in keys if res[k] is not None]
    both = sum(1 for k in built if res[k] and out[k]["fails_recorded"])
    only_rec = sum(1 for k in built if not res[k] and out[k]["fails_recorded"])
    only_here = sum(1 for k in built if res[k] and not out[k]["fails_recorded"])
    neither = sum(1 for k in built if not res[k] and not out[k]["fails_recorded"])
    print(f"{a}: {len(keys)} versions, {len(tests)} tests; fail a test in the record and here: {both}; in the record only: {only_rec}; "
          f"here only: {only_here}; in neither: {neither}; did not build: {len(keys) - len(built)}", flush=True)
