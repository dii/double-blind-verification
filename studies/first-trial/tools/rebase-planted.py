#!/usr/bin/env python3
"""rebase-planted.py: carry each planted fault from the handover it was planted in to a later one.

  rebase-planted.py OLD_WORK NEW_WORK PLANTED_DIR OUT_DIR

A planter plants its faults in copies of one handover. When the producer hands over again, the
same faults are wanted in copies of the new handover, so that a refusal can be put down to the
planted fault and not to something the old handover already had. For each copy this takes the new
handover and puts in the planter's change, file by file:
  the planter did not touch the file          -> the new handover's file
  the producer did not touch it since          -> the planter's file
  both touched it                              -> a three-way merge (git merge-file); a conflict
                                                  means the copy is not carried over, and says so
FAULT.md is copied as it is. A copy of the work unchanged ("already-...") is not carried over: its
fault is a statement about the old handover. Nothing here reads the check.
"""
import filecmp
import os
import shutil
import subprocess
import sys

SKIP = {"build", ".git"}


def files(root):
    out = set()
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP]
        out |= {os.path.relpath(os.path.join(base, n), root) for n in names}
    return out


def same(a, b):
    return os.path.exists(a) and os.path.exists(b) and filecmp.cmp(a, b, shallow=False)


def main():
    old, new, planted, out = (os.path.realpath(p) for p in sys.argv[1:5])
    os.makedirs(out, exist_ok=True)
    index = []
    for name in sorted(os.listdir(planted)):
        src = os.path.join(planted, name)
        if not os.path.isdir(src):
            continue
        if name.startswith("already-"):
            print(f"{name}: not carried over (a statement about the old handover)")
            continue
        dst = os.path.join(out, name)
        if os.path.exists(dst):
            sys.exit(f"{dst} is already there")
        shutil.copytree(new, dst, ignore=shutil.ignore_patterns(*SKIP))
        notes, failed = [], False
        for rel in sorted(files(src) | files(old)):
            p, o, n, d = (os.path.join(x, rel) for x in (src, old, new, dst))
            if rel == "FAULT.md":
                shutil.copy2(p, d)
            elif same(p, o):
                continue                                   # planter did not touch it
            elif not os.path.exists(p):                    # planter removed it
                if os.path.exists(d):
                    os.remove(d)
                notes.append(f"removed {rel}")
            elif same(o, n) or not os.path.exists(o):      # producer did not touch it, or the planter added it
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copy2(p, d)
                notes.append(f"planter's {rel}")
            else:                                          # both touched it
                r = subprocess.run(["git", "merge-file", "-p", p, o, n], capture_output=True)
                if r.returncode != 0:
                    failed = True
                    notes.append(f"CONFLICT in {rel}")
                else:
                    with open(d, "wb") as f:
                        f.write(r.stdout)
                    notes.append(f"merged {rel}")
        if failed:
            shutil.move(dst, dst + ".conflict")
        else:
            index.append(name)
        print(f"{name}: {'NOT carried over' if failed else 'carried over'} ({'; '.join(notes)})")
    # the index, with the lines of the copies that were carried over
    keep = []
    for line in open(os.path.join(planted, "INDEX.md")):
        if any(f"`{n}`" in line for n in index):
            keep.append(line)
    with open(os.path.join(out, "INDEX.md"), "w") as f:
        f.writelines(keep)
    print(f"{len(index)} carried over, index of {len(keep)} lines")


if __name__ == "__main__":
    main()
