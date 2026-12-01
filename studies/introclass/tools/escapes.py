#!/usr/bin/env python3
"""escapes.py ASSIGNMENT...: look at each student version that the benchmark's own results call faulty and that
both deciding checks pass.

For each such version and each benchmark test its metadata lists as failed, it gives: what the benchmark recorded
the version printing, whether the benchmark's own rule calls that right, what the version prints here for the
same input (built and run in the subject box, as the checks run it), and whether the rule calls that right.
A failure that does not show here cannot be seen by any check run here. It prints the test's input, which is the
benchmark's public material, and never the version's source."""
import ast
import glob
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location("ic", os.path.join(HERE, "ic.py"))
ic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ic)


def rule(a):
    src = open(os.path.join(ic.root(a), "inputs", "compare.py")).read()
    ns = {}
    exec(compile(src, "compare.py", "exec"), ns)
    f = ns[f"check_{a}"]
    def right(out, truth, inp):
        try:
            return bool(f(None, out, truth, inp))
        except Exception as e:
            return f"rule failed: {type(e).__name__}"
    return right


def text(recorded):
    """The benchmark keeps each output as the text of a Python bytes value."""
    try:
        return ast.literal_eval(recorded).decode(errors="replace")
    except Exception:
        return str(recorded)


totals = {}
for a in sys.argv[1:]:
    right = rule(a)
    st = ic.state(a)
    rows = []
    for f in sorted(glob.glob(os.path.join(ic.root(a), "students-meta", "*.json"))):
        key = os.path.basename(f)[:-5]
        name = "student-" + key
        m = json.load(open(f))
        failed = [(box, str(t)) for box in ("blackbox", "whitebox") for t in ((m.get(box) or {}).get("fail") or [])]
        if not failed:
            continue
        if not all(all(v == "pass" for v in (ic.load_summary(a, c, name) or {"x": "no"}).values()) for c in st["checks"]):
            continue
        for box, t in failed:
            tdir = os.path.join(ic.BENCH, a, "tests", box)
            inp = open(os.path.join(tdir, t + ".in"), errors="replace").read()
            truth = open(os.path.join(tdir, t + ".out"), errors="replace").read()
            rec = (m.get("output") or {}).get(box, {}).get(t) or []
            rec_texts = sorted(set(text(x) for x in rec))
            here = ic.run_input(a, os.path.join(ic.root(a), "students", key), inp, f"escape-{key}-{box}-{t}")
            rows.append({"version": name, "test": f"{box}/{t}", "input": inp, "nondeterministic": bool(m.get("nondeterministic")),
                         "recorded_distinct_outputs": len(rec_texts),
                         "recorded_right": [right(x, truth, inp) for x in rec_texts][:3],
                         "here_right": right(here, truth, inp), "here_same_as_recorded": here in rec_texts})
    shows = sum(1 for r in rows if r["here_right"] is not True)
    versions = sorted(set(r["version"] for r in rows))
    v_show = sorted(set(r["version"] for r in rows if r["here_right"] is not True))
    print(f"{a}: {len(versions)} versions faulty by the benchmark's results and passed by both checks; {len(rows)} failed tests among them; "
          f"the failure shows here on {shows} tests, in {len(v_show)} versions")
    for r in rows:
        print("   ", r["version"], r["test"], "input", repr(r["input"][:40]), "| recorded right:", r["recorded_right"],
              "| right here:", r["here_right"], "| nondeterministic flag:", r["nondeterministic"])
    totals[a] = (len(versions), len(v_show))
print("versions faulty by the benchmark and passed by both checks, and those whose failure shows here:", totals)
