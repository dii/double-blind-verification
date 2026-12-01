#!/usr/bin/env python3
"""pc-run.py: the PC stage's runner. It takes in a version of the check, builds a piece of work,
runs the check on it twice, and writes what came back into the record.

  pc-run.py take-check [--from-seat check-builder] [--runner runner]
  pc-run.py subject NAME SRC_DIR --kind work|wrong|planted [--fault FAULT_FILE] [--check VERSION]
                                 [--runner runner] [--runs 2]

Everything runs in the runner's seat, through seat-fence. A piece of work is built and run inside
subject-box, where it sees its own folder and one scratch folder and nothing else, so the program
under check cannot read the check. The check runs outside that box and reaches the program only
through a small wrapper it is given as PROGRAM.

What is written, all in the "check" part of the record, which no producer sees:
  check-version   a copy of the check as taken in, named by the hash of its files
  check-result    for one piece of work: the verdict on each requirement from each run, whether the
                  runs agree, and the raw detail; the full result is a JSON file under results/
Nothing here is sent to a producer. Refusals are written from these results by another step.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import record  # noqa: E402

ROOT = record.ROOT
FENCE = os.path.join(HERE, "seat-fence")
# The pilot's component has 15 requirements, is built with "make pc" and gives one program. A later
# component says otherwise through the environment: IVAE_REQ_COUNT, IVAE_BUILD (a command line, or
# "none"), IVAE_PROGRAM (the program's path inside the work), IVAE_REQ_PREFIX (the letter of its
# requirements), and IVAE_CHECK_HAL: the folder of the check that is built into the work. That folder
# is copied into the work as .check-hal before the build, so the build command names HAL=.check-hal.
PREFIX = os.environ.get("IVAE_REQ_PREFIX", "C")
REQS = [f"{PREFIX}{i}" for i in range(1, int(os.environ.get("IVAE_REQ_COUNT", "15")) + 1)]
CHECK_HAL = os.environ.get("IVAE_CHECK_HAL", "")
# IVAE_PROGRAM_PREFIX: words put in front of the program inside the box, for example "setarch x86_64 -R",
# so that a program whose behaviour depends on where memory lands behaves the same from run to run.
PROGRAM_PREFIX = os.environ.get("IVAE_PROGRAM_PREFIX", "")
# IVAE_SUBJECT_BOX: "each" (the default) starts the program in its own box every time the check runs it, so that
# the work cannot read the check that judges it. "build-only" builds the piece in the box and then lets the check
# start the built program directly, inside the runner's fence. That is for a check which starts the program
# thousands of times on work nobody will change in answer to it (a study's judge on a benchmark's programs):
# a box for every start made the kernel the bottleneck there (IntroClass study, 28 November 2026).
SUBJECT_BOX = os.environ.get("IVAE_SUBJECT_BOX", "each")
BUILD = os.environ.get("IVAE_BUILD", "make pc")
PROGRAM = os.environ.get("IVAE_PROGRAM", "build/pc/settings-store")


def tree_hash(folder):
    h = hashlib.sha256()
    for base, dirs, names in os.walk(folder):
        dirs.sort()
        for n in sorted(names):
            p = os.path.join(base, n)
            h.update(os.path.relpath(p, folder).encode())
            h.update(record.sha(p).encode())
    return h.hexdigest()


def fenced(seat, cmd, timeout, stdin=None):
    """Run cmd in the runner's seat. Returns (exit code, stdout, stderr, seconds)."""
    t0 = time.time()
    try:
        env = {"HOME": os.environ["HOME"], "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8"}
        # IVAE_PASS_ENV: names of variables, separated by commas, that are handed on to the check and through it
        # to the work, for example where packages are kept (the stlink-mcp study, 28 November 2026).
        for name in filter(None, os.environ.get("IVAE_PASS_ENV", "").split(",")):
            if name in os.environ:
                env[name] = os.environ[name]
        p = subprocess.run([FENCE, os.path.join(ROOT, "seats", seat), "--"] + cmd, input=stdin, capture_output=True, text=True, timeout=timeout,
                           env=env)
        return p.returncode, p.stdout, p.stderr, round(time.time() - t0, 1)
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return 124, out, "timed out", round(time.time() - t0, 1)


def take_check(args):
    src = os.path.join(ROOT, "seats", args.from_seat, "check")
    if not os.path.isfile(os.path.join(src, "run-check")):
        sys.exit(f"pc-run: no check/run-check in the seat {args.from_seat}")
    runner = os.path.join(ROOT, "seats", args.runner)
    version = tree_hash(src)[:12]
    dst = os.path.join(runner, "check", version)
    if not os.path.exists(dst):
        shutil.copytree(src, dst)
    tools = os.path.join(runner, "tools")
    os.makedirs(tools, exist_ok=True)
    shutil.copy2(os.path.join(HERE, "subject-box"), os.path.join(tools, "subject-box"))
    files = [os.path.join(b, n) for b, _, ns in os.walk(dst) for n in ns]
    record.add("check", "check-version", "operator",
               f"check version {version} taken in from the seat {args.from_seat}",
               files=sorted(files), fields={"version": version, "built_by": args.from_seat})
    print(version)


def latest_check(runner):
    folder = os.path.join(ROOT, "seats", runner, "check")
    versions = sorted(os.listdir(folder), key=lambda v: os.path.getmtime(os.path.join(folder, v)))
    return versions[-1]


def parse_verdicts(stdout):
    verdicts = {}
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("req") in REQS and o.get("verdict") in ("pass", "refuse", "not_checked"):
            verdicts[o["req"]] = {"verdict": o["verdict"], "detail": str(o.get("detail", ""))}
    return verdicts


def subject(args):
    runner_name = args.runner
    runner = os.path.join(ROOT, "seats", runner_name)
    version = args.check or latest_check(runner_name)
    check = os.path.join(runner, "check", version, "run-check")
    box = os.path.join(runner, "tools", "subject-box")
    # one folder for each version of the check, so the same piece can be run under a later version
    sub = os.path.join(runner, "subjects", version, args.name)
    if os.path.exists(sub) or os.path.exists(os.path.join(runner, "subjects", args.name)) and version == "641cbdd795cd":
        sys.exit(f"pc-run: {args.name} has already been run under check {version}; a name is used once for each version")
    os.makedirs(os.path.dirname(sub), exist_ok=True)
    shutil.copytree(args.src, sub, ignore=shutil.ignore_patterns("build", ".git"))
    if CHECK_HAL:
        shutil.copytree(os.path.join(runner, "check", version, CHECK_HAL), os.path.join(sub, ".check-hal"))
    fault = open(args.fault).read().strip() if args.fault else ""
    result = {"name": args.name, "kind": args.kind, "check_version": version, "subject_hash": tree_hash(sub)[:12],
              "fault": fault, "subject_box": SUBJECT_BOX, "runs": []}

    if BUILD == "none":
        code, out, err, secs = 0, "", "", 0.0
    else:
        code, out, err, secs = fenced(runner_name, [box, sub, "--"] + BUILD.split(), 300)
    program = os.path.join(sub, PROGRAM)
    out_build = out + err
    result["build"] = {"exit": code, "seconds": secs, "tail": out_build[-600:], "program_made": os.path.isfile(program)}

    if result["build"]["program_made"]:
        for k in range(1, args.runs + 1):
            scratch = os.path.join(runner, "scratch", version, f"{args.name}-{k}")
            os.makedirs(scratch)
            with open(os.path.join(scratch, "build.log"), "w") as f:
                f.write(out_build)
            with open(os.path.join(scratch, "build.exit"), "w") as f:
                f.write(f"{result['build']['exit']}\n")
            wrapper = os.path.join(runner, "subjects", version, f"{args.name}.run{k}")
            with open(wrapper, "w") as f:
                if SUBJECT_BOX == "build-only":
                    f.write("#!/bin/bash\n"
                            "# What the check is given as PROGRAM: the built work, started directly (IVAE_SUBJECT_BOX=build-only).\n"
                            f'exec {PROGRAM_PREFIX + " " if PROGRAM_PREFIX else ""}{program} "$@"\n')
                else:
                    f.write("#!/bin/bash\n"
                            "# What the check is given as PROGRAM: the work, run where it cannot see the check.\n"
                            f"cwd=$(pwd -P)\ncase $cwd in {scratch}*) export SUBJECT_BOX_CHDIR=$cwd ;; esac\n"
                            f'exec {box} {sub} {scratch} -- {PROGRAM_PREFIX + " " if PROGRAM_PREFIX else ""}{program} "$@"\n')
            os.chmod(wrapper, 0o755)
            code, out, err, secs = fenced(runner_name, ["python3", check, wrapper, scratch],
                                         int(os.environ.get("IVAE_CHECK_TIMEOUT", "900")))
            result["runs"].append({"run": k, "exit": code, "seconds": secs, "verdicts": parse_verdicts(out),
                                   "stderr_tail": err[-400:], "unparsed_lines": sum(
                                       1 for ln in out.splitlines() if ln.strip() and not ln.strip().startswith("{"))})

    # one line per requirement: the verdict if every run agrees, else "does not repeat"
    summary = {}
    for r in REQS:
        seen = [run["verdicts"].get(r, {}).get("verdict", "no verdict") for run in result["runs"]]
        summary[r] = "not built" if not seen else (seen[0] if len(set(seen)) == 1 else "does not repeat")
        # the check's second version gives "pass" with a detail that starts "partial:" when its time
        # for a requirement ran out with no problem found; that is not a full pass and is kept apart
        if summary[r] == "pass" and any(run["verdicts"][r]["detail"].startswith("partial:") for run in result["runs"]):
            summary[r] = "pass (partial)"
    result["summary"] = summary

    out_dir = os.path.join(ROOT, "results", version)
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, args.name + ".json")
    with open(out_file, "w") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    counts = {v: sum(1 for x in summary.values() if x == v) for v in sorted(set(summary.values()))}
    record.add("check", "check-result", "operator",
               f"{args.kind} {args.name} under check {version}: {counts}",
               files=[out_file], fields={"name": args.name, "kind": args.kind, "check_version": version,
                                         "subject_hash": result["subject_hash"], **{k: v for k, v in summary.items()}})
    print(json.dumps({"name": args.name, "kind": args.kind, "check": version, "built": result["build"]["program_made"],
                      "summary": summary}))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("take-check")
    t.add_argument("--from-seat", default="check-builder")
    t.add_argument("--runner", default="runner")
    s = sub.add_parser("subject")
    s.add_argument("name")
    s.add_argument("src")
    s.add_argument("--kind", required=True, choices=("work", "wrong", "planted"))
    s.add_argument("--fault")
    s.add_argument("--check")
    s.add_argument("--runner", default="runner")
    s.add_argument("--runs", type=int, default=2)
    args = ap.parse_args()
    os.makedirs(os.path.join(ROOT, "seats", args.runner), exist_ok=True)
    (take_check if args.cmd == "take-check" else subject)(args)


if __name__ == "__main__":
    sys.exit(main())
