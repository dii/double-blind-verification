#!/usr/bin/env python3
"""try-already.py: run the request a planter gives for a fault it says the work already has.

  try-already.py WORK_DIR PLANTED_DIR [NAME...]

For each folder already-* in PLANTED_DIR (or the names given), take the first block of code after
the words "Request that shows it" in its FAULT.md, send each of its lines as one request to
WORK_DIR/occur inside the subject box, and print the request, the program's answer, and what the
FAULT.md says the requirement needs, so that the operator can see whether the stated fault is there.
It judges nothing. Component C only: the program reads JSON lines.
"""
import os
import re
import subprocess
import sys
import tempfile

BOX = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "..", "first-trial", "tools", "subject-box"))


def blocks_after(text, words):
    i = text.find(words)
    if i == -1:
        return None
    m = re.search(r"```[a-z]*\n(.*?)```", text[i:], re.S)
    return m.group(1) if m else None


def main():
    work, planted = (os.path.realpath(p) for p in sys.argv[1:3])
    names = sys.argv[3:] or sorted(n for n in os.listdir(planted) if n.startswith("already-"))
    for n in names:
        fault = open(os.path.join(planted, n, "FAULT.md")).read()
        req = blocks_after(fault, "Request that shows it") or blocks_after(fault, "request")
        need = re.search(r"\*\*The requirement needs:\*\*(.*?)(\n\n|\Z)", fault, re.S)
        print(f"== {n}")
        if not req:
            print("   no request block found in FAULT.md")
            continue
        scratch = tempfile.mkdtemp(prefix="try-already-", dir=os.environ.get("TRIAL_WORK"))
        p = subprocess.run([BOX, work, scratch, "--", os.path.join(work, "occur")], input=req.strip() + "\n",
                           capture_output=True, text=True, timeout=120)
        print("   sent:   ", req.strip()[:400].replace("\n", "\n            "))
        print("   answer: ", (p.stdout.strip() or f"(nothing; exit {p.returncode}; {p.stderr.strip()[-200:]})")[:600].replace("\n", "\n            "))
        if need:
            print("   needs:  ", " ".join(need.group(1).split())[:400])


if __name__ == "__main__":
    main()
