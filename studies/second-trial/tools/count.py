import os
#!/usr/bin/env python3
"""Totals from strength.py --json: refused on the stated requirement, of those countable."""
import json, subprocess, sys, os
args = sys.argv[1:]
out = subprocess.run(["python3", os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "..", "first-trial", "tools", "strength.py")] + args + ["--json"], capture_output=True, text=True, env=os.environ).stdout
d = json.loads(out)
t = d["table"]
ref = sum(len(v["refused"]) for v in t.values())
cnt = sum(len(v["refused"]) + len(v["missed"]) + len(v["unsteady"]) + len(v["no proof"]) for v in t.values())
base = sum(len(v["base refused"]) for v in t.values())
print(f"refused {ref} of {cnt} countable ({base} set aside, base refused)")
