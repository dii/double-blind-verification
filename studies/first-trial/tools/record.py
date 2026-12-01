#!/usr/bin/env python3
"""record.py: the trial's record, in three parts that are only ever added to.

  record.py add PART KIND --who HAND [--text TEXT] [--file PATH]... [--set KEY=VALUE]...
  record.py show PART [KIND]

PART is one of:
  sent    what was sent to producers: each verdict and refusal as sent, each dispute outcome
  check   about the check: versions, results on faulty work and on the work, strength, rulings
  rest    intent versions, approvals, claims, what each hand was given, costs, release decisions

Each entry is one JSON line with the time, who wrote it, its kind, free text, the files it names
with their sha256, and any fields. Nothing is ever changed or removed: a correction is a new entry
that names the entry it corrects (--set corrects=<n>). The record lives outside the workspace,
under ~/.local/state/ivae-trial/record/, where no seat can read it.
"""
import argparse
import fcntl
import hashlib
import json
import os
import sys
import time

ROOT = os.path.expanduser(os.environ.get("IVAE_TRIAL", "~/.local/state/ivae-trial"))
PARTS = ("sent", "check", "rest")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
    return h.hexdigest()


def add(part, kind, who, text="", files=(), fields=None):
    assert part in PARTS, part
    os.makedirs(os.path.join(ROOT, "record"), exist_ok=True)
    path = os.path.join(ROOT, "record", part + ".jsonl")
    listed = [{"name": os.path.basename(p), "path": p, "sha256": sha(p)} for p in files]
    with open(path, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)          # two seats can return in the same second
        f.seek(0)
        n = sum(1 for _ in f) + 1
        entry = {"n": n, "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "part": part, "kind": kind, "who": who,
                 "text": text, "files": listed, "fields": fields or {}}
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def show(part, kind=None):
    path = os.path.join(ROOT, "record", part + ".jsonl")
    if not os.path.exists(path):
        return
    with open(path) as f:
        for line in f:
            e = json.loads(line)
            if kind and e["kind"] != kind:
                continue
            files = ", ".join(f"{x['name']} {x['sha256'][:12]}" for x in e["files"])
            print(f"{e['n']:>4} {e['at']} {e['who']:<16} {e['kind']:<22} {e['text'][:100]}"
                  + (f"  [{files}]" if files else "") + (f"  {e['fields']}" if e["fields"] else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("part", choices=PARTS)
    a.add_argument("kind")
    a.add_argument("--who", required=True)
    a.add_argument("--text", default="")
    a.add_argument("--file", action="append", default=[])
    a.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    s = sub.add_parser("show")
    s.add_argument("part", choices=PARTS)
    s.add_argument("kind", nargs="?")
    args = ap.parse_args()
    if args.cmd == "add":
        fields = dict(kv.split("=", 1) for kv in args.set)
        e = add(args.part, args.kind, args.who, args.text, args.file, fields)
        print(f"{args.part} #{e['n']}")
    else:
        show(args.part, args.kind)


if __name__ == "__main__":
    sys.exit(main())
