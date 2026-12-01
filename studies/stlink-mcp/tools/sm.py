#!/usr/bin/env python3
"""sm.py: run the steps of the stlink-mcp study's first cut, by script.

  sm.py checks | readings | follow | plant | map | take-first | runs-first | take | runs | baseline | stated | follow-stated | status

The study's folder is ~/.local/state/ivae-trial-sm: trees/ holds the project's code at each commit used, inputs/ the
public material and the approved intent, seats/ one folder for each seat, results/ what the runner wrote. The plan
and the rules are in ../README.md. The operator starts a step and reads its log and counts; it does not open a check.

  checks    both check builders, from the approved intent and the public material
  readings  a seat compares what the builders assumed and prepares the points for the owner
  follow    both builders follow the owner's rulings (inputs/rulings.md, inputs/intent.md as its next version)
  plant     both planters, from the intent and the source code as of the starting point
  map       the fresh reader maps the nineteen later-fixed defects to the intent
  take-first  the two checks as built, before the rulings, are taken in to be run apart
  stated    a seat restates the planters' reported faults in the intent's words
  follow-stated  both builders get the restated faults; their checks are taken in again
  take      both checks are taken in by the runner
  runs      each check twice on the starting point, on the code before and after each later fix, on the release,
            and on every planted copy; the starting point is run again at the end as a control
  baseline  the project's own tests of the starting point on every planted copy
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.realpath(__file__))
STUDY = os.path.realpath(os.path.join(HERE, ".."))
PILOT = os.path.realpath(os.path.join(STUDY, "..", "first-trial", "tools"))
NOTE = os.path.realpath(os.path.join(STUDY, "..", "second-trial", "continue-note.md"))
BRIEFS = os.path.join(STUDY, "briefs")
ROOT = os.path.expanduser(os.environ.get("SM_STATE", "~/.local/state/ivae-trial-sm"))
INPUTS = os.path.join(ROOT, "inputs")
REPO = os.path.expanduser(os.environ.get("STLINK_MCP_REPO", "stlink-mcp"))   # a checkout of github.com/dii/stlink-mcp
BASE = "cf6b9cf"
FIXES = ["c6c764b", "376081d", "e788258", "1374d6b", "9df2dc9", "8f906a6", "c35b2f7"]
RELEASE = "4082f46"
CLAUDE = "claude-opus-5-5"
GEMINI = {"check": "gemini-4-carbon", "planter": "gemini-4-hydrogen"}
PACKAGES = os.path.join(ROOT, "seats", "runner", "packages")
LAUNCHER = """#!/bin/sh
# Start this tree's server with the study's packages. The work under check is this tree's src/.
d=$(dirname "$(readlink -f "$0")")
exec env PYTHONPATH="$IVAE_SM_PACKAGES:$d/src" PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m stlink_mcp "$@"
"""
plock = threading.Lock()


def log(*words):
    with plock:
        print(time.strftime("%H:%M:%S"), *words, flush=True)


def state():
    p = os.path.join(ROOT, "state.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def set_state(**kv):
    st = state()
    st.update(kv)
    json.dump(st, open(os.path.join(ROOT, "state.json"), "w"), indent=1)


def reqs():
    return len(set(re.findall(r"^\*\*T(\d+) ", open(os.path.join(INPUTS, "intent.md")).read(), re.M)))


def env(extra=None):
    e = dict(os.environ, IVAE_TRIAL=ROOT, IVAE_REQ_PREFIX="T", IVAE_REQ_COUNT=str(reqs()), IVAE_BUILD="none",
             IVAE_PROGRAM="run-server", IVAE_CHECK_TIMEOUT="600", IVAE_PASS_ENV="IVAE_SM_PACKAGES,SUBJECT_BOX_RO",
             IVAE_SM_PACKAGES=PACKAGES, SUBJECT_BOX_RO=PACKAGES)
    e.update(extra or {})
    return e


def record(part, kind, who, text, files=(), **fields):
    cmd = ["python3", os.path.join(PILOT, "record.py"), "add", part, kind, "--who", who, "--text", text]
    for f in files:
        cmd += ["--file", f]
    for k, v in fields.items():
        cmd += ["--set", f"{k}={v}"]
    subprocess.run(cmd, env=env(), capture_output=True, text=True)


def stage(name, files):
    d = os.path.join(ROOT, "stage", name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    out = []
    for src, dst in files:
        t = os.path.join(d, dst)
        os.makedirs(os.path.dirname(t), exist_ok=True)
        if os.path.isdir(src):
            shutil.copytree(src, t, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        else:
            shutil.copy2(src, t)
        out.append(os.path.join(d, dst.split("/")[0]))
    return sorted(set(out))


def seat(name, role, brief, gives, family="claude", kind="check", timeout=3600):
    """One seat run. A Gemini seat stopped by the usage limit waits for the reset and goes on with a note."""
    role_f, brief_f = os.path.join(BRIEFS, role), os.path.join(BRIEFS, brief)

    def call(brief_path):
        runner, model = ("agy", GEMINI[kind]) if family == "gemini" else ("claude", CLAUDE)
        cmd = ["python3", os.path.join(PILOT, "seat-run"), name, "--runner", runner, "--model", model,
               "--role", role_f, "--brief", brief_path, "--timeout", str(timeout)]
        if runner == "agy":
            cmd += ["--effort", "high"]
        for g in gives:
            cmd += ["--give", g]
        p = subprocess.run(cmd, env=env(), capture_output=True, text=True)
        line = (p.stdout.strip().splitlines() or ["{}"])[-1]
        try:
            res = json.loads(line)
        except ValueError:
            res = {"exit": p.returncode, "is_error": True}
        err = ""
        try:
            err = (json.load(open(res["final_message"][:-3] + ".json")).get("agy") or {}).get("error") or ""
        except (KeyError, OSError, ValueError):
            pass
        res["error"], res["model"] = err, model
        return res

    def with_note():
        text = open(brief_f).read()
        if text.startswith("---\n"):
            text = text[text.find("\n---\n", 4) + 5:].lstrip("\n")
        d = os.path.join(ROOT, "stage", "continue-briefs")
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, f"{int(time.time() * 1000)}-{os.path.basename(brief_f)}")
        open(out, "w").write(open(NOTE).read().split("\n---\n", 1)[-1].lstrip("\n") + "\n" + text)
        return out

    res = call(brief_f)
    tries = 0
    while family == "gemini" and "quota" in (res.get("error") or "").lower() and tries < 6:
        t = res["error"].split("Resets in", 1)[-1][:40]
        wait = sum(int(n) * {"d": 86400, "h": 3600, "m": 60, "s": 1}[u] for n, u in re.findall(r"(\d+)\s*([dhms])", t)) or 1800
        log(f"{name}: stopped by Gemini's usage limit, said to reset in {wait} s; waiting")
        time.sleep(wait + 120)
        tries += 1
        res = call(with_note())
    if (res.get("is_error") or res.get("exit")) and "quota" not in (res.get("error") or "").lower():
        log(f"{name}: run failed ({(res.get('error') or str(res))[:160]}); one more try")
        res = call(with_note())
    log(f"{name}: returned from {res.get('model')}, exit {res.get('exit')}, {res.get('seconds')} s"
        + (f", US${res['cost_usd']:.2f} at API prices, on the subscription" if res.get("cost_usd") else ""))
    return res


def together(jobs):
    with ThreadPoolExecutor(max(1, len(jobs))) as ex:
        return [f.result() for f in [ex.submit(j) for j in jobs]]


def public():
    """What every builder may see: the approved intent and the public material."""
    return [(os.path.join(INPUTS, "intent.md"), "intent.md"), (os.path.join(INPUTS, "tools.json"), "tools.json"),
            (os.path.join(INPUTS, "contract.md"), "contract.md"), (os.path.join(INPUTS, "recorded"), "recorded"),
            (os.path.join(INPUTS, "install-layout.txt"), "install-layout.txt"),
            (os.path.join(INPUTS, "interface-reference.md"), "interface-reference.md")]


# ---------------------------------------------------------------- the steps

def step_checks():
    gives = stage("checks", public() + [(os.path.join(ROOT, "env", "sp"), "packages")])
    together([lambda: seat("check-claude", "role-check-builder.txt", "brief-check-builder-1.md", gives, "claude", "check", 5400),
              lambda: seat("check-gemini", "role-check-builder.txt", "brief-check-builder-1.md", gives, "gemini", "check", 5400)])


def step_readings():
    files = [(os.path.join(INPUTS, "intent.md"), "intent.md"), (os.path.join(INPUTS, "questions-answered.md"), "questions-answered.md")]
    tmp = os.path.join(ROOT, "stage", "readings-src")
    os.makedirs(tmp, exist_ok=True)
    for i, fam in enumerate(("claude", "gemini")):
        p = os.path.join(ROOT, "seats", f"check-{fam}", "check", "READINGS.md")
        t = os.path.join(tmp, f"builder-{i + 1}.md")
        open(t, "w").write(open(p).read() if os.path.exists(p) else "This builder wrote no readings file.\n")
        files.append((t, f"readings/builder-{i + 1}.md"))
    seat("readings", "role-readings.txt", "brief-readings.md", stage("readings", files), "claude", "check", 2400)
    record("rest", "readings-compared", "readings", "The two check builders' recorded readings, merged into points for the owner's ruling, each with a suggested answer",
           [os.path.join(ROOT, "seats", "readings", "points.md")])


def step_follow():
    gives = stage("follow", [(os.path.join(INPUTS, "intent.md"), "intent.md"), (os.path.join(INPUTS, "rulings.md"), "rulings.md")])
    together([lambda: seat("check-claude", "role-check-builder.txt", "brief-follow-rulings.md", gives, "claude", "check", 3600),
              lambda: seat("check-gemini", "role-check-builder.txt", "brief-follow-rulings.md", gives, "gemini", "check", 3600)])


def step_plant():
    base = os.path.join(ROOT, "trees", BASE)
    gives = stage("plant", [(os.path.join(INPUTS, "intent.md"), "intent.md"), (os.path.join(base, "src"), "work/src"),
                            (os.path.join(base, "README.md"), "work/README.md")])
    # SM_FAMILIES names the planters to start, so that a Gemini seat is never started beside another Gemini seat.
    fams = [f for f in os.environ.get("SM_FAMILIES", "claude,gemini").split(",") if f]
    together([lambda f=f: seat(f"planter-{f}", "role-planter.txt", "brief-planter.md", gives, f, "planter", 5400) for f in fams])
    for fam in fams:
        s = os.path.join(ROOT, "seats", f"planter-{fam}")
        record("check", "faulty-work-made", f"planter-{fam}", f"Copies of the source as of the starting point with planted faults, by the {fam} planter, and the faults it says the code already has",
               [f for f in (os.path.join(s, "planted", "INDEX.md"), os.path.join(s, "ALREADY.md")) if os.path.exists(f)], family=fam)


def step_map():
    gives = stage("map", [(os.path.join(INPUTS, "intent.md"), "intent.md"), (os.path.join(INPUTS, "NEEDS.md"), "NEEDS.md"),
                          (os.path.join(INPUTS, "defects.md"), "defects.md")])
    seat("defect-reader", "role-defect-reader.txt", "brief-defect-reader.md", gives, "claude", "check", 2400)
    record("rest", "defects-mapped", "defect-reader", "Each of the nineteen later-fixed defects mapped to the approved intent and to the needs file of the starting point, by a fresh reader who has seen no check and no result",
           [os.path.join(ROOT, "seats", "defect-reader", "mapping.md")])


def take(seat_name):
    p = subprocess.run(["python3", os.path.join(PILOT, "pc-run.py"), "take-check", "--from-seat", seat_name], env=env(), capture_output=True, text=True)
    v = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
    if not re.fullmatch(r"[0-9a-f]{12}", v):
        raise RuntimeError(f"take-check from {seat_name} failed: {p.stdout[-200:]} {p.stderr[-300:]}")
    return v


def step_take():
    vs = [take("check-claude"), take("check-gemini")]
    set_state(checks=vs)
    record("check", "checks-taken", "operator", f"Both checks taken in: Claude's as {vs[0]}, Gemini's as {vs[1]}", claude=vs[0], gemini=vs[1])
    log("checks taken:", vs)


def step_stated():
    """Step 8, first half: a seat that sees no source restates the planters' reported faults in the intent's words."""
    files = [(os.path.join(INPUTS, "intent.md"), "intent.md")]
    tmp = os.path.join(ROOT, "stage", "stated-src")
    os.makedirs(tmp, exist_ok=True)
    n = 0
    for fam in ("claude", "gemini"):
        p = os.path.join(ROOT, "seats", f"planter-{fam}", "ALREADY.md")
        if os.path.exists(p) and open(p).read().strip():
            n += 1
            t = os.path.join(tmp, f"report-{n}.md")
            shutil.copy2(p, t)
            files.append((t, f"reports/report-{n}.md"))
    if not n:
        log("stated: no planter reported a fault the code already has")
        return
    seat("stated", "role-stated.txt", "brief-stated.md", stage("stated", files), "claude", "check", 2400)
    out = os.path.join(ROOT, "seats", "stated", "stated.md")
    record("rest", "stated-faults-restated", "stated", "The faults the planters say the code of the starting point already has, restated in the intent's words by a seat that sees no source", [out] if os.path.exists(out) else [])


def step_follow_stated():
    """Step 8, second half: both builders get the restated faults; their checks are then taken in under a third name."""
    src = os.path.join(ROOT, "seats", "stated", "stated.md")
    text = open(src).read()
    leak = sorted(set(re.findall(r"\b[\w/]+\.py\b|\bline[s]? \d+", text)))
    if leak:
        raise SystemExit(f"stated.md names source files or lines, not sent: {leak[:8]}")
    gives = stage("follow-stated", [(os.path.join(INPUTS, "intent.md"), "intent.md"), (src, "stated.md")])
    together([lambda: seat("check-claude", "role-check-builder.txt", "brief-stated-faults.md", gives, "claude", "check", 3600),
              lambda: seat("check-gemini", "role-check-builder.txt", "brief-stated-faults.md", gives, "gemini", "check", 3600)])
    vs = [take("check-claude"), take("check-gemini")]
    set_state(checks_stated=vs)
    record("check", "checks-taken-after-stated-faults", "operator", f"Both checks taken in after the stated faults: Claude's as {vs[0]}, Gemini's as {vs[1]}", claude=vs[0], gemini=vs[1])
    log("checks after stated faults:", vs)


def step_take_first():
    """The checks as built, before the owner's rulings on the builders' readings: kept, and run apart."""
    vs = [take("check-claude"), take("check-gemini")]
    set_state(checks_before=vs)
    record("check", "checks-taken-before-rulings", "operator", f"Both checks taken in as built, before the rulings on the builders' readings: Claude's as {vs[0]}, Gemini's as {vs[1]}", claude=vs[0], gemini=vs[1])
    log("checks as built, before rulings:", vs)


def piece_for_tree(commit):
    d = os.path.join(ROOT, "stage", "pieces", f"tree-{commit}")
    if not os.path.exists(d):
        shutil.copytree(os.path.join(ROOT, "trees", commit), d)
        open(os.path.join(d, "run-server"), "w").write(LAUNCHER)
        os.chmod(os.path.join(d, "run-server"), 0o755)
    return d


def piece_for_planted(fam, name):
    d = os.path.join(ROOT, "stage", "pieces", f"planted-{fam}-{name}")
    if not os.path.exists(d):
        shutil.copytree(os.path.join(ROOT, "trees", BASE), d)
        shutil.rmtree(os.path.join(d, "src"))
        shutil.copytree(os.path.join(ROOT, "seats", f"planter-{fam}", "planted", name, "src"), os.path.join(d, "src"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        open(os.path.join(d, "run-server"), "w").write(LAUNCHER)
        os.chmod(os.path.join(d, "run-server"), 0o755)
    return d


def planted():
    out = []
    for fam in ("claude", "gemini"):
        pd = os.path.join(ROOT, "seats", f"planter-{fam}", "planted")
        for n in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
            if os.path.isdir(os.path.join(pd, n, "src")) and os.path.exists(os.path.join(pd, n, "FAULT.md")):
                out.append((fam, n))
    return out


def pc_run(name, src, kind, version, fault=None):
    out = os.path.join(ROOT, "results", version, name + ".json")
    if os.path.exists(out):
        return
    runner = os.path.join(ROOT, "seats", "runner")
    for path in [os.path.join(runner, "subjects", version, name)] + [os.path.join(runner, "subjects", version, f"{name}.run{k}") for k in (1, 2)] + \
                [os.path.join(runner, "scratch", version, f"{name}-{k}") for k in (1, 2)]:
        if os.path.exists(path):
            aside = os.path.join(runner, "stopped", f"{int(time.time())}-{version}")
            os.makedirs(aside, exist_ok=True)
            os.rename(path, os.path.join(aside, os.path.basename(path)))
    cmd = ["python3", os.path.join(PILOT, "pc-run.py"), "subject", name, src, "--kind", kind, "--check", version]
    if fault:
        cmd += ["--fault", fault]
    subprocess.run(cmd, env=env(), capture_output=True, text=True)


def run_many(pieces, versions, slots=None):
    slots = slots or int(os.environ.get("SM_SLOTS", "3"))
    todo = [(n, s, k, f, v) for v in versions for (n, s, k, f) in pieces if not os.path.exists(os.path.join(ROOT, "results", v, n + ".json"))]
    with ThreadPoolExecutor(slots) as ex:
        list(ex.map(lambda t: pc_run(t[0], t[1], t[2], t[4], t[3]), todo))
    return len(todo)


def summary(version, name):
    p = os.path.join(ROOT, "results", version, name + ".json")
    return json.load(open(p))["summary"] if os.path.exists(p) else None


def tree_pieces():
    trees = [BASE]
    for f in FIXES:
        parent = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", f + "^"], capture_output=True, text=True).stdout.strip()
        trees += [parent, f]
    trees.append(RELEASE)
    return [(f"tree-{c}", piece_for_tree(c), "work", None) for c in dict.fromkeys(trees)]


def step_runs_first():
    """The checks as built before the rulings, on the code at every commit. Reported apart; decides nothing."""
    vs = state()["checks_before"]
    pieces = tree_pieces()
    n = run_many(pieces, vs)
    log(f"runs-first: {n} runs of the code at {len(pieces)} commits under the checks as built before the rulings")
    stamp = time.strftime("%H%M%S")
    run_many([(f"again-{stamp}-tree-{BASE}", piece_for_tree(BASE), "work", None)], vs)
    bad = [v for v in vs if summary(v, f"again-{stamp}-tree-{BASE}") != summary(v, f"tree-{BASE}")]
    if bad:
        log("CONTROL FAILED: the starting point's verdicts changed when run again under", bad)
        record("check", "control-failed", "operator", f"The starting point run again after the batch gave different verdicts under {' '.join(bad)} (checks as built before the rulings); the batch is not used until it is made again")
        raise SystemExit(1)
    log("control: the starting point run again gives the same verdicts under both checks as built before the rulings")
    record("check", "control-run", "operator", "The starting point run again after the runs of the checks as built before the rulings: every verdict the same under both")


def step_runs():
    vs = state()["checks"]
    pieces = tree_pieces()
    n = run_many(pieces, vs)
    log(f"runs: {n} runs of the code at {len(pieces)} commits under both checks")
    pl = [(f"planted-{fam}-{name}", piece_for_planted(fam, name), "planted", os.path.join(ROOT, "seats", f"planter-{fam}", "planted", name, "FAULT.md")) for fam, name in planted()]
    n = run_many(pl, vs)
    log(f"runs: {n} runs of {len(pl)} planted copies under both checks")
    before = [v for v in state().get("checks_before", []) if v not in vs]
    if before:
        n = run_many(pieces, before)
        log(f"runs: {n} runs of the code at {len(pieces)} commits under the checks as built before the rulings")
    after = [v for v in state().get("checks_stated", []) if v not in vs + before]
    if after:
        n = run_many(pieces + pl, after)
        log(f"runs: {n} runs of the code and the planted copies under the checks after the stated faults")
    stamp = time.strftime("%H%M%S")
    run_many([(f"again-{stamp}-tree-{BASE}", piece_for_tree(BASE), "work", None)], vs + before + after)
    # Rule 1: a verdict that does not repeat is not used. A requirement whose verdict did not repeat on the
    # starting point, in the first run or in this one, is named and left out of the comparison.
    bad, loose = [], []
    for v in vs + before + after:
        a, b = summary(v, f"tree-{BASE}"), summary(v, f"again-{stamp}-tree-{BASE}")
        for t in sorted(set(a) | set(b), key=lambda x: int(x[1:])):
            if "does not repeat" in (a.get(t), b.get(t)):
                loose.append(f"{v}:{t}")
            elif a.get(t) != b.get(t):
                bad.append(f"{v}:{t} {a.get(t)} then {b.get(t)}")
    if loose:
        log("control: verdicts on the starting point that did not repeat, not used:", " ".join(loose))
    if bad:
        log("CONTROL FAILED: the starting point's verdicts changed when run again:", "; ".join(bad))
        record("check", "control-failed", "operator", f"The starting point run again after the batch gave different verdicts ({'; '.join(bad)}); the batch is not used until it is made again")
        raise SystemExit(1)
    log(f"control: the starting point run again gives the same verdicts under all {len(vs + before + after)} checks" + (f", apart from {len(loose)} that did not repeat" if loose else ""))
    record("check", "control-run", "operator", f"The starting point run again after the batch of runs: every repeating verdict the same under all {len(vs + before + after)} check versions run" + (f"; verdicts that did not repeat on the starting point and are not used: {' '.join(loose)}" if loose else ""))


def step_baseline():
    """The project's own tests as of the starting point, on the starting point and on every planted copy."""
    box = os.path.join(PILOT, "subject-box")
    out_dir = os.path.join(ROOT, "baseline")
    os.makedirs(out_dir, exist_ok=True)

    def one(name, src):
        out = os.path.join(out_dir, name + ".json")
        if os.path.exists(out):
            return
        d = os.path.join(ROOT, "stage", "baseline", name)
        if os.path.exists(d):
            shutil.rmtree(d)
        shutil.copytree(src, d, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        scratch = os.path.join(ROOT, "stage", "baseline", name + "-scratch")
        os.makedirs(scratch, exist_ok=True)
        e = dict(os.environ, SUBJECT_BOX_RO=PACKAGES, SUBJECT_BOX_CHDIR=d)
        try:
            p = subprocess.run([box, d, scratch, "--", "env", f"PYTHONPATH={PACKAGES}:{d}/src", "PYTHONDONTWRITEBYTECODE=1", f"HOME={scratch}",
                                "/usr/bin/python3", "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider", "-rf", "--no-header"],
                               capture_output=True, text=True, timeout=600, env=e)
            text, code = p.stdout, p.returncode
        except subprocess.TimeoutExpired:
            text, code = "timed out", 124
        failed = sorted(set(re.findall(r"^FAILED (\S+)", text, re.M)))
        errors = sorted(set(re.findall(r"^ERROR (\S+)", text, re.M)))
        tail = text.strip().splitlines()[-1] if text.strip() else ""
        json.dump({"name": name, "exit": code, "failed": failed, "errors": errors, "tail": tail}, open(out, "w"), indent=1)

    jobs = [("tree-" + BASE, piece_for_tree(BASE))] + [(f"planted-{fam}-{name}", piece_for_planted(fam, name)) for fam, name in planted()]
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda j: one(*j), jobs))
    base = json.load(open(os.path.join(out_dir, "tree-" + BASE + ".json")))
    log(f"baseline: the project's own tests on {len(jobs)} trees; on the starting point: {base['tail']}; failing there: {base['failed'] + base['errors']}")


STEPS = {"checks": step_checks, "readings": step_readings, "follow": step_follow, "plant": step_plant, "map": step_map,
         "take-first": step_take_first, "runs-first": step_runs_first, "take": step_take, "stated": step_stated, "follow-stated": step_follow_stated, "runs": step_runs, "baseline": step_baseline}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in list(STEPS) + ["status"]:
        sys.exit(__doc__)
    if sys.argv[1] == "status":
        print(state(), "requirements:", reqs() if os.path.exists(os.path.join(INPUTS, "intent.md")) else "no approved intent yet")
        sys.exit(0)
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    log(f"step {sys.argv[1]}: start")
    STEPS[sys.argv[1]]()
    log(f"step {sys.argv[1]}: done")
