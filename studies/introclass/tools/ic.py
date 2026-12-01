#!/usr/bin/env python3
"""ic.py: run the IntroClass study's pipeline for one or more assignments, step by step, by script.

  ic.py run ASSIGNMENT... [--until STEP] [--only STEP]
  ic.py status ASSIGNMENT...

Each assignment has its own trial folder, ~/.local/state/ivae-trial-ic-<assignment>, with seats, a
record and results, as in the trials. The steps run in order; each leaves a marker when done, so a run
that stops can be started again and goes on from where it was. Claude seats of one step run side by
side. Gemini seats run one at a time across all assignments (one lock), and a seat stopped by the
usage limit waits for the reset and is started again in its folder with the note of
studies/second-trial/continue-note.md in front of its brief.

The operator starts this and reads its log and its counts. What passes from one side to the other is
written by a seat: refusals by a writer on the checks' side, rulings by the stand-in for the holder of
the needs, shown faults by the confirmer. The plan and the rules are in ../README.md.

Steps: intent build readings follow take works bases wrongs plant confirm final students judge
"""
import argparse
import contextlib
import fcntl
import json
import os
import random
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
BENCH = os.path.expanduser(os.environ.get("INTROCLASS", "IntroClass"))
STATE = os.path.expanduser("~/.local/state")
STEPS = ["intent", "build", "readings", "follow", "take", "works", "bases", "wrongs", "plant", "confirm",
         "final", "students", "judge"]
ONE_LINE = {"checksum": "compute a simple checksum of a string", "digits": "compute the number of digits in an integer",
            "grade": "compute the letter grade corresponding to a percentage score",
            "median": "compute the median of three numbers", "smallest": "compute the smallest of three numbers",
            "syllables": "compute the number of English syllables in a string"}
CLAUDE = {"producer": "claude-sonnet-5-5", "wrong": "claude-sonnet-5-5", "check": "claude-opus-5-5",
          "planter": "claude-opus-5-5", "strong": "claude-opus-5-5", "writer": "claude-sonnet-5-5"}
# Gemini seats try these in order. A seat whose first choice is stopped by a limit of the service goes on
# with the next, and the record names the model.
GEMINI = {"check": ["gemini-4-carbon", "gemini-4-argon", "gemini-4-hydrogen"],
          "producer": ["gemini-4-hydrogen", "gemini-4-argon"], "wrong": ["gemini-4-hydrogen", "gemini-4-argon"],
          "planter": ["gemini-4-hydrogen", "gemini-4-argon"]}
blocked_until = {}                      # Gemini model -> the time its usage limit is said to reset
BUILD = "gcc -w -std=gnu99 -fpermissive -o prog prog.c -lm"
GEMINI_LOCK = os.path.join(STATE, "ivae-ic-gemini.lock")
CLAUDE_SLOTS = threading.Semaphore(int(os.environ.get("IC_CLAUDE_SLOTS", "8")))
# Pieces run at one time, counted across every ic.py process on this machine. A judge run starts many programs at
# once by itself, so far fewer of those run side by side: twelve at a time put the machine's load above 150 on the
# first assignment and every judge run ended at its time limit (27 November).
RUN_SLOTS = int(os.environ.get("IC_RUN_SLOTS", "6"))
JUDGE_SLOTS = int(os.environ.get("IC_JUDGE_SLOTS", "4"))
# No piece is started while the machine's one-minute load is above this, and pieces start a few seconds apart.
# A check or a judge starts programs side by side on its own, so a count of pieces does not bound the load: on
# 27 November three assignments ran their faulty work at once, the load passed four times the number of processors, and programs
# known to be right were refused on every requirement. tools/gate-hold lowers the number of places while running.
LOAD_MAX = float(os.environ.get("IC_LOAD_MAX", "1000"))
# The load figure turned out to be a poor measure here: on 28 November it stood at 146 while seven in ten processors
# were idle, because it also counts the many short-lived sandboxes that wait a moment in the kernel while they are
# set up. So the limit is on how busy the processors are: no piece is started while more than this share of all
# processors, in percent, was in use over the last two seconds.
CPU_MAX = float(os.environ.get("IC_CPU_MAX", "60"))
START_GAP = float(os.environ.get("IC_START_GAP", "3"))      # seconds between one piece's start and the next
JUDGE_TIMEOUT = os.environ.get("IC_JUDGE_TIMEOUT", "1500")
print_lock = threading.Lock()


def cpu_busy(seconds=2.0):
    """The share of all processors in use over the next `seconds`, in percent, from /proc/stat."""
    def snap():
        v = [int(x) for x in open("/proc/stat").readline().split()[1:9]]
        return sum(v), v[3] + v[4]
    total0, idle0 = snap()
    time.sleep(seconds)
    total1, idle1 = snap()
    return 100.0 * (1 - (idle1 - idle0) / max(1, total1 - total0))


@contextlib.contextmanager
def gate(name, slots):
    """Hold one of `slots` places named `name`, shared by every ic.py process through lock files."""
    d = os.path.join(STATE, "ivae-ic-gates")
    os.makedirs(d, exist_ok=True)
    # Wait a moment before the first try. Without it the thread that has just given a place back takes it again
    # at once for its next piece, and the others, which look only every second or two, never get one: on
    # 27 November the last run of a known-good check waited more than an hour behind six such threads.
    time.sleep(0.5 + 1.5 * random.random())
    while True:
        for i in range(slots):
            f = open(os.path.join(d, f"{name}-{i}.lock"), "w")
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                f.close()
                continue
            try:
                yield
            finally:
                f.close()
            return
        time.sleep(1 + random.random())


def log(a, *words):
    with print_lock:
        print(time.strftime("%H:%M:%S"), f"[{a}]", *words, flush=True)


def root(a):
    return os.path.join(STATE, f"ivae-trial-ic-{a}")


def env_for(a, extra=None):
    e = dict(os.environ, IVAE_TRIAL=root(a), IVAE_REQ_PREFIX="Q", IVAE_BUILD=BUILD, IVAE_PROGRAM="prog",
             IVAE_CHECK_TIMEOUT="300", IVAE_PROGRAM_PREFIX="setarch x86_64 -R")
    st = state(a)
    if st.get("reqs"):
        e["IVAE_REQ_COUNT"] = str(st["reqs"])
    e.update(extra or {})
    return e


def state(a):
    p = os.path.join(root(a), "state.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def set_state(a, **kv):
    st = state(a)
    st.update(kv)
    os.makedirs(root(a), exist_ok=True)
    with open(os.path.join(root(a), "state.json"), "w") as f:
        json.dump(st, f, indent=1)


def done(a, step):
    return os.path.exists(os.path.join(root(a), "steps", step))


def mark(a, step):
    os.makedirs(os.path.join(root(a), "steps"), exist_ok=True)
    open(os.path.join(root(a), "steps", step), "w").write(time.strftime("%F %T\n"))


def record(a, part, kind, who, text, files=(), **fields):
    cmd = ["python3", os.path.join(PILOT, "record.py"), "add", part, kind, "--who", who, "--text", text]
    for f in files:
        cmd += ["--file", f]
    for k, v in fields.items():
        cmd += ["--set", f"{k}={v}"]
    subprocess.run(cmd, env=env_for(a), capture_output=True, text=True)


def stage(a, name, files):
    """Copy files into a fresh staging folder under the assignment's root and return the paths given."""
    d = os.path.join(root(a), "stage", name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    out = []
    for src, dst in files:
        t = os.path.join(d, dst)
        os.makedirs(os.path.dirname(t), exist_ok=True)
        if os.path.isdir(src):
            shutil.copytree(src, t, ignore=shutil.ignore_patterns("build", ".git", "__pycache__", "prog"))
        else:
            shutil.copy2(src, t)
        out.append(os.path.join(d, dst.split("/")[0]))
    return sorted(set(out))


def with_note(brief):
    text = open(brief).read()
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        text = text[end + 5:].lstrip("\n") if end != -1 else text
    d = os.path.join(STATE, "ivae-ic-continue-briefs")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f"{int(time.time() * 1000)}-{os.path.basename(brief)}")
    open(out, "w").write(open(NOTE).read().split("\n---\n", 1)[-1].lstrip("\n") + "\n" + text)
    return out


def seat(a, name, role, brief, gives, family, kind, timeout=3600):
    """Run one seat and return seat-run's result line as a dict (with 'error' for a Gemini failure)."""
    role_f, brief_f = os.path.join(BRIEFS, role), os.path.join(BRIEFS, brief)

    def call(brief_path, model):
        runner = "agy" if family == "gemini" else "claude"
        cmd = ["python3", os.path.join(PILOT, "seat-run"), name, "--runner", runner, "--model", model,
               "--role", role_f, "--brief", brief_path, "--timeout", str(timeout)]
        if runner == "agy":
            cmd += ["--effort", "high"]
        for g in gives:
            cmd += ["--give", g]
        p = subprocess.run(cmd, env=env_for(a), capture_output=True, text=True)
        line = (p.stdout.strip().splitlines() or ["{}"])[-1]
        try:
            res = json.loads(line)
        except ValueError:
            res = {"exit": p.returncode, "is_error": True, "stderr": p.stderr[-300:]}
        err = ""
        try:
            raw = json.load(open(res["final_message"][:-3] + ".json"))
            err = (raw.get("agy") or {}).get("error") or ""
        except (KeyError, OSError, ValueError):
            pass
        res["error"], res["model"] = err, model
        return res

    def failed(res):
        return bool(res.get("is_error") or res.get("exit"))

    if family == "gemini":
        with open(GEMINI_LOCK, "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            res, started = {}, False
            for _ in range(10):
                free = [m for m in GEMINI[kind] if blocked_until.get(m, 0) <= time.time()]
                if not free:
                    wait = max(60, min(blocked_until[m] for m in GEMINI[kind]) - time.time() + 60)
                    log(a, f"{name}: every Gemini model for this seat is at its usage limit; waiting {round(wait)} s")
                    time.sleep(wait)
                    continue
                res = call(with_note(brief_f) if started else brief_f, free[0])
                started = True
                if "quota" in (res.get("error") or "").lower():
                    t = res["error"].split("Resets in", 1)[-1][:40]
                    wait = sum(int(n) * k for n, u in re.findall(r"(\d+)\s*([dhms])", t)
                               for k in [{"d": 86400, "h": 3600, "m": 60, "s": 1}[u]]) or 1800
                    blocked_until[free[0]] = time.time() + wait + 120
                    log(a, f"{name}: {free[0]} stopped by its usage limit, said to reset in {wait} s")
                    continue
                if failed(res) and not res.get("retried"):
                    log(a, f"{name}: run failed on {free[0]} ({(res.get('error') or str(res))[:160]}); one more try")
                    res = call(with_note(brief_f), free[0])
                    res["retried"] = True
                break
    else:
        with CLAUDE_SLOTS:
            res = call(brief_f, CLAUDE[kind])
            if failed(res):
                log(a, f"{name}: first run failed ({str(res)[:160]}); one more try")
                res = call(with_note(brief_f), CLAUDE[kind])
    log(a, f"{name}: returned from {res.get('model')}, exit {res.get('exit')}, {res.get('seconds')} s"
        + (f", US${res['cost_usd']:.2f} at API prices, on the subscription" if res.get("cost_usd") else ""))
    return res


def together(jobs):
    """Run callables side by side and wait for all."""
    with ThreadPoolExecutor(max(1, len(jobs))) as ex:
        return [f.result() for f in [ex.submit(j) for j in jobs]]


def pc_run(a, name, src, kind, version, fault=None, heavy=False):
    cmd = ["python3", os.path.join(PILOT, "pc-run.py"), "subject", name, src, "--kind", kind, "--check", version]
    if fault:
        cmd += ["--fault", fault]
    out = os.path.join(root(a), "results", version, name + ".json")
    if os.path.exists(out):
        return json.load(open(out))["summary"]
    runner = os.path.join(root(a), "seats", "runner")
    stale = [os.path.join(runner, "subjects", version, name)] + \
            [os.path.join(runner, "subjects", version, f"{name}.run{k}") for k in (1, 2)] + \
            [os.path.join(runner, "scratch", version, f"{name}-{k}") for k in (1, 2)]
    for path in stale:
        if os.path.exists(path):
            aside = os.path.join(runner, "stopped", f"{int(time.time())}-{version}")
            os.makedirs(aside, exist_ok=True)
            os.rename(path, os.path.join(aside, os.path.basename(path)))
    with gate("judge", JUDGE_SLOTS) if heavy else gate("run", RUN_SLOTS):
        with gate("start", 1):
            while cpu_busy() > CPU_MAX or os.getloadavg()[0] > LOAD_MAX:
                time.sleep(3 + 3 * random.random())
            p = subprocess.Popen(cmd, env=env_for(a, {"IVAE_CHECK_TIMEOUT": JUDGE_TIMEOUT, "IVAE_SUBJECT_BOX": "build-only"} if heavy else None),
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(START_GAP)
        p.wait()
    return json.load(open(out))["summary"] if os.path.exists(out) else None


def run_many(a, pieces, versions, heavy=False):
    """pieces: (name, src, kind, fault). Run each under each check version, several at a time."""
    todo = [(n, s, k, f, v) for v in versions for (n, s, k, f) in pieces
            if not os.path.exists(os.path.join(root(a), "results", v, n + ".json"))]
    with ThreadPoolExecutor(JUDGE_SLOTS if heavy else RUN_SLOTS) as ex:
        list(ex.map(lambda t: pc_run(a, t[0], t[1], t[2], t[4], t[3], heavy), todo))
    return len(todo)


def take(a, seat_name):
    p = subprocess.run(["python3", os.path.join(PILOT, "pc-run.py"), "take-check", "--from-seat", seat_name],
                       env=env_for(a), capture_output=True, text=True)
    v = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
    if not re.fullmatch(r"[0-9a-f]{12}", v):
        raise RuntimeError(f"take-check from {seat_name} failed: {p.stdout[-200:]} {p.stderr[-300:]}")
    return v


def refused(summary):
    """The requirements a check refused, a piece that would not build counting as refused on each."""
    return [k for k, v in (summary or {}).items() if v in ("refuse", "not built")]


def intent_path(a, v):
    return os.path.join(root(a), "intent", f"v{v}.md")


def latest_intent(a):
    return intent_path(a, 2 if os.path.exists(intent_path(a, 2)) else 1)


def keep_handover(a, fam):
    n = state(a).get(f"handover_{fam}", 0) + 1
    src = os.path.join(root(a), "seats", f"producer-{fam}", "work")
    dst = os.path.join(root(a), "handovers", f"{fam}-h{n}", "work")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("build", ".git", "__pycache__", "prog"))
    set_state(a, **{f"handover_{fam}": n})
    files = sorted(os.path.join(b, f) for b, _, fs in os.walk(dst) for f in fs)
    record(a, "rest", "handover", f"producer-{fam}", f"Handover {n} of the {fam} producer, kept as handed over", files[:40],
           handover=n, family=fam)
    return n, dst


def handover_dir(a, fam, n=None):
    n = n or state(a)[f"handover_{fam}"]
    return os.path.join(root(a), "handovers", f"{fam}-h{n}", "work")


def write_refusals(a, tag, piece, versions, for_whom):
    """A writer on the checks' side turns both checks' results on one piece into sent.md. Returns its path or None."""
    res = [(v, os.path.join(root(a), "results", v, piece + ".json")) for v in versions]
    if not any(refused(json.load(open(p))["summary"]) for _, p in res):
        return None
    gives = stage(a, f"writer-{tag}", [(latest_intent(a), "intent.md")] +
                  [(p, f"results/check-{i + 1}.json") for i, (_, p) in enumerate(res)])
    name = f"writer-{tag}"
    seat(a, name, "role-refusal-writer.txt", "brief-refusal-writer.md", gives, "claude", "writer", 900)
    sent = os.path.join(root(a), "seats", name, "sent.md")
    if not os.path.exists(sent):
        return None
    out = os.path.join(root(a), "sent", f"{tag}.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copy2(sent, out)
    record(a, "sent", "refusal", name, f"What {for_whom} is sent on {piece}: the requirements either check refused, in the intent's words",
           [out], piece=piece, checks=" ".join(versions))
    return out


def producer_round(a, fam, sent):
    gives = stage(a, f"producer-{fam}-next", [(latest_intent(a), "intent.md"), (sent, "sent.md")])
    seat(a, f"producer-{fam}", "role-producer.txt", "brief-producer-2.md", gives, fam, "producer", 2400)
    return keep_handover(a, fam)


# ---------------------------------------------------------------- the steps

def step_intent(a):
    src = os.path.join(BENCH, a, "tests", f"{a}.c")
    tests_py = open(os.path.join(BENCH, "bin", "genprog_tests.py")).read()
    m = re.search(rf"^    def check_{a}\(.*?(?=^    def |\Z)", tests_py, re.M | re.S)
    d = os.path.join(root(a), "inputs")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "assignment.txt"), "w").write(f"{a}: {ONE_LINE[a]}\n")
    shutil.copy2(src, os.path.join(d, "reference.c"))
    open(os.path.join(d, "compare.py"), "w").write(
        "# The course's rule for deciding whether an output is right for this program.\n"
        "# test_output is what the program under test printed, the other output is the reference's,\n"
        "# and test_input is the input both were given. It returns True when the output is right.\n"
        "import re, string\n\n" + re.sub(r"^    ", "", m.group(0), flags=re.M))
    gives = [os.path.join(d, f) for f in ("assignment.txt", "reference.c", "compare.py")] + \
            [os.path.join(STUDY, "intent-questions.md")]
    seat(a, "intent", "role-intent-author.txt", "brief-intent.md", gives, "claude", "strong", 2400)
    out = os.path.join(root(a), "seats", "intent", "intent.md")
    text = open(out).read()
    n = len(set(re.findall(r"^\*\*Q(\d+) ", text, re.M)))
    if n < 2:
        raise RuntimeError(f"the intent has {n} requirements of the form **Qn ...**")
    os.makedirs(os.path.dirname(intent_path(a, 1)), exist_ok=True)
    shutil.copy2(out, intent_path(a, 1))
    set_state(a, reqs=n)
    record(a, "rest", "intent-written", "intent", f"The intent's first version, {n} requirements, written by a seat from the reference program and the course's rule for a right output",
           [intent_path(a, 1), os.path.join(root(a), "seats", "intent", "ANSWERS.md")], version=1, reqs=n)


def step_build(a):
    gives = stage(a, "v1", [(intent_path(a, 1), "intent.md")])
    together([
        lambda: seat(a, "producer-claude", "role-producer.txt", "brief-producer-1.md", gives, "claude", "producer"),
        lambda: seat(a, "check-claude", "role-check-builder.txt", "brief-check-builder-1.md", gives, "claude", "check"),
        lambda: seat(a, "producer-gemini", "role-producer.txt", "brief-producer-1.md", gives, "gemini", "producer"),
        lambda: seat(a, "check-gemini", "role-check-builder.txt", "brief-check-builder-1.md", gives, "gemini", "check"),
    ])


def step_readings(a):
    s = os.path.join(root(a), "seats")
    files = [(intent_path(a, 1), "intent.md"), (os.path.join(root(a), "inputs", "reference.c"), "reference.c"),
             (os.path.join(root(a), "inputs", "compare.py"), "compare.py")]
    tmp = os.path.join(root(a), "stage", "readings-src")
    os.makedirs(tmp, exist_ok=True)
    for i, (who, path) in enumerate([("producer", "producer-claude/work"), ("producer", "producer-gemini/work"),
                                     ("check builder", "check-claude/check"), ("check builder", "check-gemini/check")]):
        p = os.path.join(s, path, "READINGS.md")
        t = os.path.join(tmp, f"{who.replace(' ', '-')}-{i % 2 + 1}.md")
        open(t, "w").write(open(p).read() if os.path.exists(p) else "This builder wrote no readings file.\n")
        files.append((t, f"readings/{os.path.basename(t)}"))
    gives = stage(a, "holder", files)
    seat(a, "holder", "role-holder.txt", "brief-holder-1.md", gives, "claude", "strong", 2400)
    h = os.path.join(s, "holder")
    v2, sent = os.path.join(h, "intent.md"), os.path.join(h, "sentences.md")
    has = os.path.exists(sent) and len(open(sent).read().strip()) > 20 and os.path.exists(v2)
    if has:
        n = len(set(re.findall(r"^\*\*Q(\d+) ", open(v2).read(), re.M)))
        if n != state(a)["reqs"]:
            raise RuntimeError(f"the holder's intent has {n} requirements, the first version {state(a)['reqs']}")
        shutil.copy2(v2, intent_path(a, 2))
    set_state(a, rulings=bool(has))
    rul = os.path.join(h, "rulings.md")
    text = open(rul).read() if os.path.exists(rul) else ""
    record(a, "rest", "rulings", "holder", "The readings the four builders assumed, ruled on by the stand-in for the holder of the needs from the reference program's behaviour"
           + ("; sentences added to the intent as its second version" if has else "; no sentence was added"),
           [f for f in (rul, sent, intent_path(a, 2)) if os.path.exists(f)],
           points=len(re.findall(r"^Ruling:|^\s*-?\s*`?Ruling:", text, re.M)),
           disagreed=len(re.findall(r"Builders agreed: no", text)), overruled=len(re.findall(r"overruled: yes", text)))


def step_follow(a):
    if not state(a).get("rulings"):
        return
    gives = stage(a, "v2", [(intent_path(a, 2), "intent.md"),
                            (os.path.join(root(a), "seats", "holder", "sentences.md"), "sentences.md")])
    together([
        lambda: seat(a, "producer-claude", "role-producer.txt", "brief-follow-rulings.md", gives, "claude", "producer", 1800),
        lambda: seat(a, "check-claude", "role-check-builder.txt", "brief-follow-rulings.md", gives, "claude", "check", 2400),
        lambda: seat(a, "producer-gemini", "role-producer.txt", "brief-follow-rulings.md", gives, "gemini", "producer", 1800),
        lambda: seat(a, "check-gemini", "role-check-builder.txt", "brief-follow-rulings.md", gives, "gemini", "check", 2400),
    ])


def step_take(a):
    for fam in ("claude", "gemini"):
        keep_handover(a, fam)
    vs = [take(a, "check-claude"), take(a, "check-gemini")]
    set_state(a, checks=vs)
    record(a, "check", "checks-taken", "operator", f"Both checks taken in after the rulings: Claude's as {vs[0]}, Gemini's as {vs[1]}", claude=vs[0], gemini=vs[1])


def step_works(a):
    vs = state(a)["checks"]
    for fam in ("claude", "gemini"):
        n = state(a)[f"handover_{fam}"]
        piece = f"work-{fam}-h{n}"
        run_many(a, [(piece, handover_dir(a, fam), "work", None)], vs)
        sent = write_refusals(a, piece, piece, vs, f"the {fam} producer")
        if sent:
            n2, d2 = producer_round(a, fam, sent)
            run_many(a, [(f"work-{fam}-h{n2}", d2, "work", None)], vs)
        log(a, f"work {fam}: " + "; ".join(
            f"h{k} refused under " + "/".join(str(len(refused(json.load(open(os.path.join(root(a), 'results', v, f'work-{fam}-h{k}.json')))['summary']))) for v in vs)
            for k in range(n, state(a)[f"handover_{fam}"] + 1)))


def step_bases(a):
    gives = stage(a, "base", [(latest_intent(a), "intent.md")])
    together([lambda f=f: seat(a, f"wrong-{f}", "role-fault-maker.txt", "brief-wrong-base.md", gives, f, "wrong", 1800)
              for f in ("claude", "gemini")])
    vs = state(a)["checks"]
    for fam in ("claude", "gemini"):
        run_many(a, [(f"base1-wrong-{fam}", os.path.join(root(a), "seats", f"wrong-{fam}", "base"), "work", None)], vs)


def step_wrongs(a):
    vs = state(a)["checks"]

    def one(fam):
        files = [(latest_intent(a), "intent.md")]
        sent = write_refusals(a, f"base-{fam}", f"base1-wrong-{fam}", vs, f"the {fam} maker of wrong versions")
        if sent:
            files.append((sent, "base-refusals.md"))
        idx = os.path.join(root(a), "seats", f"wrong-{fam}", "wrong", "INDEX.md")
        if os.path.exists(idx):          # this maker already returned its set in a run that stopped afterwards
            log(a, f"wrong-{fam}: its set is already made; not started again")
        else:
            seat(a, f"wrong-{fam}", "role-fault-maker.txt", "brief-wrong-versions.md", stage(a, f"wrong-{fam}", files), fam, "wrong", 3600)
        record(a, "check", "faulty-work-made", f"wrong-{fam}", f"Wrong versions made from the intent by the {fam} maker",
               [idx] if os.path.exists(idx) else [], faulty_kind="wrong", family=fam)
    together([lambda f=f: one(f) for f in ("claude", "gemini")])


def step_plant(a):
    def one(planter, work):
        gives = stage(a, f"plant-{planter}-on-{work}", [(latest_intent(a), "intent.md"), (handover_dir(a, work), "work")])
        name = f"planter-{planter}-on-{work}"
        idx = os.path.join(root(a), "seats", name, "planted", "INDEX.md")
        if os.path.exists(idx):
            log(a, f"{name}: its set is already made; not started again")
        else:
            seat(a, name, "role-fault-maker.txt", "brief-planter.md", gives, planter, "planter", 3600)
        record(a, "check", "faulty-work-made", name, f"Copies of the {work} producer's handover {state(a)[f'handover_{work}']} with planted faults, by the {planter} planter",
               [idx] if os.path.exists(idx) else [], faulty_kind="planted", planter=planter, work=work, base=state(a)[f"handover_{work}"])
    if not state(a).get("planted_on"):
        set_state(a, planted_on={w: state(a)[f"handover_{w}"] for w in ("claude", "gemini")})
    together([lambda p=p, w=w: one(p, w) for p in ("claude", "gemini") for w in ("claude", "gemini")])


def run_input(a, src_dir, text, tag):
    """Build a copy of a one-file program in the box and return what it prints for one input."""
    d = os.path.join(root(a), "seats", "runner", "confirm", tag)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    shutil.copy2(os.path.join(src_dir, "prog.c"), os.path.join(d, "prog.c"))
    box = os.path.join(PILOT, "subject-box")
    subprocess.run([box, d, "--"] + BUILD.split(), capture_output=True, text=True, timeout=120)
    try:
        p = subprocess.run([box, d, "--", "setarch", "x86_64", "-R", os.path.join(d, "prog")], input=text,
                           capture_output=True, text=True, timeout=5, errors="replace")
        return p.stdout + (f"\n[exit code {p.returncode}]" if p.returncode else "")
    except subprocess.TimeoutExpired:
        return "[no answer within 5 seconds]"
    except OSError as e:
        return f"[could not be run: {e}]"


def step_confirm(a):
    os.makedirs(os.path.join(root(a), "seats", "runner"), exist_ok=True)
    files, n = [(latest_intent(a), "intent.md")], 0
    tmp = os.path.join(root(a), "stage", "faults-src")
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    for work in ("claude", "gemini"):
        for planter in ("claude", "gemini"):
            pd = os.path.join(root(a), "seats", f"planter-{planter}-on-{work}", "planted")
            for name in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
                fm = os.path.join(pd, name, "FAULT.md")
                if not name.startswith("already-") or not os.path.exists(fm):
                    continue
                text = open(fm).read()
                m = re.search(r"^INPUT:\s*\n(.*?)^END\s*$", text, re.M | re.S)
                tag = f"{work}-{planter}-{name}"
                out = run_input(a, handover_dir(a, work), m.group(1) if m else "", tag) if m else "[the statement gave no input block]"
                d = os.path.join(tmp, tag)
                os.makedirs(d)
                shutil.copy2(fm, os.path.join(d, "FAULT.md"))
                open(os.path.join(d, "OUTPUT.txt"), "w").write(out)
                files.append((d, f"faults/{tag}"))
                n += 1
    set_state(a, stated_already=n)
    if not n:
        log(a, "confirm: no planter stated a fault a work already has")
        return
    gives = stage(a, "confirmer", files)
    seat(a, "confirmer", "role-fault-confirmer.txt", "brief-fault-confirmer.md", gives, "claude", "strong", 1800)
    cdir = os.path.join(root(a), "seats", "confirmer")
    conf, allf = os.path.join(cdir, "confirmed.md"), os.path.join(cdir, "all.md")
    there = sum(1 for ln in open(allf) if re.search(r"\bthere\b", ln) and "not there" not in ln) if os.path.exists(allf) else 0
    record(a, "check", "faults-stated", "confirmer", f"{n} faults that planters say a work already has, each run with its stated input; {there} judged to be there",
           [f for f in (allf, conf) if os.path.exists(f)], stated=n, there=there)
    set_state(a, confirmed_already=there)
    if not there or not os.path.exists(conf) or len(open(conf).read().strip()) < 20:
        return
    gives = stage(a, "confirmed", [(conf, "confirmed.md")])
    together([lambda f=f: seat(a, f"check-{f}", "role-check-builder.txt", "brief-check-confirmed.md", gives, f, "check", 2400)
              for f in ("claude", "gemini")])
    vs = [take(a, "check-claude"), take(a, "check-gemini")]
    record(a, "check", "checks-taken", "operator", f"Both checks taken in again after the shown faults: Claude's as {vs[0]}, Gemini's as {vs[1]}; these faults are used up for both",
           claude=vs[0], gemini=vs[1])
    set_state(a, checks_before_confirm=state(a)["checks"], checks=vs)
    for fam in ("claude", "gemini"):
        n0 = state(a)[f"handover_{fam}"]
        piece = f"work-{fam}-h{n0}"
        run_many(a, [(piece, handover_dir(a, fam), "work", None)], vs)
        sent = write_refusals(a, piece + "-shown", piece, vs, f"the {fam} producer")
        if sent:
            n2, d2 = producer_round(a, fam, sent)
            run_many(a, [(f"work-{fam}-h{n2}", d2, "work", None)], vs)


def canary(a, tag, versions):
    """Run the programs that passed on a quiet machine once more, under new names, and say so loudly if a verdict
    differs: then the machine was too busy for the runs made just before, and they are not to be relied on."""
    known = [(f"work-{fam}-h{state(a)[f'handover_{fam}']}", handover_dir(a, fam)) for fam in ("claude", "gemini")]
    known += [(f"base1-wrong-{fam}", os.path.join(root(a), "seats", f"wrong-{fam}", "base")) for fam in ("claude", "gemini")]
    ref = os.path.join(root(a), "stage", "reference-as-work")
    if os.path.exists(os.path.join(ref, "prog.c")):
        known += [("reference", ref)]
    stamp = time.strftime("%H%M%S")
    run_many(a, [(f"canary-{tag}-{stamp}-{n}", src, "work", None) for n, src in known], versions, heavy=(tag == "judge"))
    bad = []
    for v in versions:
        for n, _ in known:
            first = load_summary(a, v, n)
            again = load_summary(a, v, f"canary-{tag}-{stamp}-{n}")
            if first and again and any(first[q] == "pass" and again.get(q) != "pass" for q in first):
                bad.append(f"{n} under {v}")
    if bad:
        log(a, f"LOAD SUSPECT after {tag}: programs that passed before do not pass now: " + "; ".join(bad))
        record(a, "check", "load-suspect", "operator", f"After the step {tag}, programs that passed on a quiet machine did not pass when run again: " + "; ".join(bad) + ". The runs of that step are not relied on until they are made again.", step=tag)
        raise RuntimeError(f"the machine was too busy during {tag}; its runs must be made again")
    log(a, f"canary after {tag}: every program that passed before still passes")


def load_summary(a, version, name):
    p = os.path.join(root(a), "results", version, name + ".json")
    return json.load(open(p))["summary"] if os.path.exists(p) else None


def faulty_pieces(a):
    out = []
    s = os.path.join(root(a), "seats")
    for fam in ("claude", "gemini"):
        w = os.path.join(s, f"wrong-{fam}", "wrong")
        for n in sorted(os.listdir(w)) if os.path.isdir(w) else []:
            if os.path.exists(os.path.join(w, n, "FAULT.md")) and os.path.exists(os.path.join(w, n, "prog.c")):
                out.append((f"wrong-{fam}-{n}", os.path.join(w, n), "wrong", os.path.join(w, n, "FAULT.md")))
        for work in ("claude", "gemini"):
            pd = os.path.join(s, f"planter-{fam}-on-{work}", "planted")
            for n in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
                if os.path.exists(os.path.join(pd, n, "FAULT.md")) and os.path.exists(os.path.join(pd, n, "prog.c")):
                    out.append((f"planted-{fam}-on-{work}-{n}", os.path.join(pd, n), "planted", os.path.join(pd, n, "FAULT.md")))
    return out


def starting_points(a):
    out = [(f"base-wrong-{fam}", os.path.join(root(a), "seats", f"wrong-{fam}", "base"), "work", None) for fam in ("claude", "gemini")]
    for fam in ("claude", "gemini"):
        for n in range(1, state(a)[f"handover_{fam}"] + 1):
            out.append((f"work-{fam}-h{n}", handover_dir(a, fam, n), "work", None))
    return out


def step_final(a):
    vs = state(a)["checks"]
    n = run_many(a, starting_points(a) + faulty_pieces(a), vs)
    log(a, f"final: {n} runs of faulty work and starting points under both checks")
    canary(a, "final", vs)


def student_pieces(a):
    d = os.path.join(root(a), "students")
    out = []
    for sid in sorted(os.listdir(os.path.join(BENCH, a))):
        sd = os.path.join(BENCH, a, sid)
        if sid == "tests" or not os.path.isdir(sd):
            continue
        for ver in sorted(os.listdir(sd)):
            src = os.path.join(sd, ver, f"{a}.c")
            if not os.path.exists(src):
                continue
            t = os.path.join(d, f"{sid[:10]}-{ver}")
            if not os.path.exists(os.path.join(t, "prog.c")):
                os.makedirs(t, exist_ok=True)
                shutil.copy2(src, os.path.join(t, "prog.c"))
                # the benchmark's own results for this version are kept outside the folder that is built and run
                meta = os.path.join(root(a), "students-meta")
                os.makedirs(meta, exist_ok=True)
                shutil.copy2(os.path.join(sd, ver, "metadata.json"), os.path.join(meta, f"{sid[:10]}-{ver}.json"))
            out.append((f"student-{sid[:10]}-{ver}", t, "work", None))
    return out


def step_students(a):
    ps = student_pieces(a)
    n = run_many(a, ps, state(a)["checks"])
    log(a, f"students: {len(ps)} versions, {n} runs under both checks")
    canary(a, "students", state(a)["checks"])


def step_judge(a):
    d = os.path.join(root(a), "inputs")
    if not state(a).get("judge"):
        gives = stage(a, "judge", [(latest_intent(a), "intent.md"), (os.path.join(d, "reference.c"), "reference.c"),
                                   (os.path.join(d, "compare.py"), "compare.py")])
        seat(a, "judge", "role-judge-builder.txt", "brief-judge.md", gives, "claude", "strong", 3600)
        v = take(a, "judge")
        set_state(a, judge=v)
        record(a, "check", "judge-version", "judge", f"The independent judge, built from the intent, the reference program and the course's rule; taken in as {v}. Not a check of the method: the measure of real faults.",
               [os.path.join(root(a), "seats", "judge", "check", "JUDGE.md")], check_version=v)
    v = state(a)["judge"]
    # A judge run that ended at its time limit says nothing about the piece. Its result is kept aside and the run is made again.
    rdir = os.path.join(root(a), "results", v)
    aside = 0
    for f in sorted(os.listdir(rdir)) if os.path.isdir(rdir) else []:
        if not f.endswith(".json"):
            continue
        r = json.load(open(os.path.join(rdir, f)))
        if r["runs"] and all(run["exit"] == 124 for run in r["runs"]):
            os.makedirs(os.path.join(rdir, "timed-out"), exist_ok=True)
            os.rename(os.path.join(rdir, f), os.path.join(rdir, "timed-out", f"{int(time.time())}-{f}"))
            aside += 1
    if aside:
        record(a, "check", "judge-runs-again", "operator", f"{aside} judge results in which every run ended at its time limit were kept aside, and those runs are made again, {JUDGE_SLOTS} pieces at a time with a limit of {JUDGE_TIMEOUT} s",
               set_aside=aside, slots=JUDGE_SLOTS, limit=JUDGE_TIMEOUT)
    ref = os.path.join(root(a), "stage", "reference-as-work")
    os.makedirs(ref, exist_ok=True)
    shutil.copy2(os.path.join(d, "reference.c"), os.path.join(ref, "prog.c"))
    n = run_many(a, [("reference", ref, "work", None)] + starting_points(a) + student_pieces(a), [v], heavy=True)
    run_many(a, [("reference", ref, "work", None)], state(a)["checks"])
    log(a, f"judge {v}: {n} runs" + (f" ({aside} made again after ending at the time limit)" if aside else ""))
    canary(a, "judge", [v])


FUNCS = {"intent": step_intent, "build": step_build, "readings": step_readings, "follow": step_follow, "take": step_take,
         "works": step_works, "bases": step_bases, "wrongs": step_wrongs, "plant": step_plant, "confirm": step_confirm,
         "final": step_final, "students": step_students, "judge": step_judge}


def run(a, until, only):
    os.makedirs(os.path.join(root(a), "seats", "runner"), exist_ok=True)
    if not state(a).get("commit"):
        commit = subprocess.run(["git", "-C", STUDY, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        set_state(a, commit=commit)
        record(a, "rest", "study-started", "operator",
               f"IntroClass study, assignment {a}: started under the plan, briefs and scripts at ivae {commit[:7]}", commit=commit)
    for step in STEPS:
        if os.path.exists(os.path.join(STATE, "ivae-ic-logs", f"{a}.stop")):
            log(a, f"a stop file is present; stopping before step {step}")
            return
        if only and step != only:
            continue
        if done(a, step) and not only:
            continue
        log(a, f"step {step}: start")
        try:
            FUNCS[step](a)
        except Exception as e:                       # one assignment stopping must not stop the others
            log(a, f"step {step}: STOPPED: {type(e).__name__}: {str(e)[:400]}")
            return
        mark(a, step)
        log(a, f"step {step}: done")
        if step == until:
            return
    log(a, "all steps done")


def set_aside(a, why):
    """Keep aside every result of faulty work, corrected bases and student versions under the deciding checks, and
    clear the markers of the two steps that made them, so that both steps are made again."""
    n = 0
    for v in state(a).get("checks", []):
        rdir = os.path.join(root(a), "results", v)
        dst = os.path.join(rdir, f"set-aside-{time.strftime('%Y%m%d-%H%M%S')}")
        for f in sorted(os.listdir(rdir)):
            if f.endswith(".json") and f.startswith(("wrong-", "planted-", "base-wrong-", "student-")):
                os.makedirs(dst, exist_ok=True)
                os.rename(os.path.join(rdir, f), os.path.join(dst, f))
                n += 1
    for step in ("final", "students"):
        m = os.path.join(root(a), "steps", step)
        if os.path.exists(m):
            os.rename(m, m + f".set-aside-{int(time.time())}")
    record(a, "check", "results-set-aside", "operator", f"{n} results of faulty work, corrected bases and student versions under the deciding checks were kept aside, and the steps that run them are made again. Why: {why}", set_aside=n)
    log(a, f"{n} results kept aside; the steps final and students will be made again")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cmd", choices=("run", "status", "set-aside"))
    ap.add_argument("--why", default="")
    ap.add_argument("assignments", nargs="+")
    ap.add_argument("--until")
    ap.add_argument("--only")
    args = ap.parse_args()
    if args.cmd == "status":
        for a in args.assignments:
            print(a, [s for s in STEPS if done(a, s)], {k: v for k, v in state(a).items()})
        return
    if args.cmd == "set-aside":
        if not args.why:
            sys.exit("set-aside needs --why")
        for a in args.assignments:
            set_aside(a, args.why)
        return
    together([lambda a=a: run(a, args.until, args.only) for a in args.assignments])


if __name__ == "__main__":
    main()
