#!/usr/bin/env python3
"""missed.py: what one version of a check did not refuse, as the makers stated it, grouped by requirement.

  missed.py CHECK_VERSION WORK_RESULT --set KIND:INDEX:PREFIX:BASE ... [--already PLANTED_DIR ...]

Run with the component's IVAE_TRIAL, IVAE_REQ_PREFIX and IVAE_REQ_COUNT. Prints, for each requirement,
the makers' one-line statements (the third field of each INDEX.md line) of every countable fault the
check passed on its stated requirement, and of every fault a planter says the decided work already has
that the check passed on the work. The lines carry no folder name, no file, and nothing of any work's
code: they are the input from which the operator writes, in the intent's words, what a check builder
is told. Nothing here is sent anywhere.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
STRENGTH = os.path.realpath(os.path.join(HERE, "..", "..", "first-trial", "tools", "strength.py"))
ROOT = os.path.expanduser(os.environ.get("IVAE_TRIAL", "~/.local/state/ivae-trial"))
PREFIX = os.environ.get("IVAE_REQ_PREFIX", "C")
REQS = [f"{PREFIX}{i}" for i in range(1, int(os.environ.get("IVAE_REQ_COUNT", "15")) + 1)]


def statements(index):
    out = {}
    for line in open(index):
        m = re.match(r"^\s*[-*|]\s*`?([A-Za-z0-9_.-]+)`?\s*[—|-]+\s*[^—|]*[—|-]+\s*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("version")
    ap.add_argument("work")
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--already", action="append", default=[])
    args = ap.parse_args()
    by_req = {r: [] for r in REQS}
    for spec in args.set:
        kind, index, prefix, base = spec.split(":")
        out = subprocess.run(["python3", STRENGTH, args.version, "--index", index, "--kind", kind, "--prefix", prefix,
                              "--base", base, "--json"], capture_output=True, text=True, env=os.environ)
        t = json.loads(out.stdout)["table"]
        st = statements(index)
        for r in REQS:
            for name in t[r]["missed"] + t[r]["unsteady"]:
                by_req[r].append((kind, st.get(name, name)))
    work = json.load(open(os.path.join(ROOT, "results", args.version, args.work + ".json")))["summary"]
    for d in args.already:
        st = statements(os.path.join(d, "INDEX.md"))
        for name, text in st.items():
            if not name.startswith("already-"):
                continue
            reqs = [r for r in re.findall(r"\b[A-Z][0-9]{1,2}\b", open(os.path.join(d, "INDEX.md")).read().split(name, 1)[1].split("\n", 1)[0]) if r in REQS]
            for r in reqs[:1]:
                if work.get(r) == "pass":
                    by_req[r].append(("in the work", text))
    for r in REQS:
        if by_req[r]:
            print(f"{r}:")
            seen = set()
            for kind, text in by_req[r]:
                if text not in seen:
                    seen.add(text)
                    print(f"  - ({kind}) {text}")


if __name__ == "__main__":
    main()
