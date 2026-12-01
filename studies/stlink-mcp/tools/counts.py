#!/usr/bin/env python3
"""Count the stlink-mcp study's measures from the result files. Reads only; writes text to stdout.

  counts.py                 the two checks named in the trial's state (as first built)
  counts.py CLAUDE GEMINI   two check versions given by name (for the checks after stated faults)

The report's counts of verdicts come from this script's output, kept in studies/stlink-mcp/results/.
"""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.expanduser(os.environ.get("SM_STATE", "~/.local/state/ivae-trial-sm"))
REPO = os.path.expanduser(os.environ.get("STLINK_MCP_REPO", "stlink-mcp"))   # a checkout of github.com/dii/stlink-mcp
BASE, RELEASE = "cf6b9cf", "4082f46"
FIXES = ["c6c764b", "376081d", "e788258", "1374d6b", "9df2dc9", "8f906a6", "c35b2f7"]

# The fresh reader's mapping (seats/defect-reader/mapping.md), entered by hand and checked against its summary table.
# defect: (fix commit, in scope, requirement broken, need written on 4 October)
MAPPED = {
    90: ("c6c764b", "yes", "T6", None), 91: ("376081d", "cannot tell", "T6", "X1"), 92: ("376081d", "no", None, "LF6"),
    93: ("376081d", "cannot tell", "T6", None), 94: ("376081d", "yes", "T9", "LP4"), 95: ("376081d", "yes", "T16", "S1"),
    96: ("e788258", "no", None, "RF4"), 97: ("e788258", "no", None, None), 98: ("e788258", "yes", "T1", "X1"),
    99: ("e788258", "no", None, "BS2"), 100: ("e788258", "no", None, None), 101: ("e788258", "no", None, None),
    102: ("e788258", "yes", None, "S1"), 103: ("e788258", "no", None, None), 104: ("1374d6b", "cannot tell", "T6", None),
    105: ("1374d6b", "yes", "T6", None), 106: ("9df2dc9", "no", None, None), 107: ("8f906a6", "no", None, None),
    108: ("c35b2f7", "no", None, "FF4"),
}


def check_mapping():
    """The table above against the reader's own summary table, row by row."""
    text = open(os.path.join(ROOT, "seats", "defect-reader", "mapping.md")).read()
    rows = re.findall(r"^\| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", text, re.M)
    bad = []
    for d, scope, req, need in rows:
        fix, s, r, n = MAPPED[int(d)]
        got_r = re.match(r"T\d+", req.strip())
        got_n = None if need.strip() == "none" else need.strip()
        if s != scope.strip() or (r or None) != (got_r.group(0) if got_r else None) or n != got_n:
            bad.append(d)
    return len(rows), bad


def parent(c):
    return subprocess.run(["git", "-C", REPO, "rev-parse", "--short", c + "^"], capture_output=True, text=True).stdout.strip()


def load(version, name):
    p = os.path.join(ROOT, "results", version, name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def verdict(version, name, req):
    r = load(version, name)
    return r["summary"].get(req, "no result") if r else "no result"


def detail(version, name, req):
    r = load(version, name)
    if not r or not r["runs"]:
        return ""
    return str(r["runs"][0]["verdicts"].get(req, {}).get("detail", "")).replace(ROOT, "<state>")


def reqs():
    text = open(os.path.join(ROOT, "inputs", "intent.md")).read()
    return ["T%d" % n for n in sorted(set(int(x) for x in re.findall(r"^\*\*T(\d+) ", text, re.M)))]


def planted():
    """(family, name, requirement stated) for every planted copy, from each planter's index."""
    out = []
    for fam in ("claude", "gemini"):
        pd = os.path.join(ROOT, "seats", f"planter-{fam}", "planted")
        idx = os.path.join(pd, "INDEX.md")
        stated = {}
        if os.path.exists(idx):
            for line in open(idx):
                m = re.match(r"\s*[-*]\s*`([^`]+)`\s*\S+\s*(T\d+)\b", line)
                if m:
                    stated[m.group(1)] = m.group(2)
        for n in sorted(os.listdir(pd)) if os.path.isdir(pd) else []:
            if os.path.isdir(os.path.join(pd, n, "src")) and os.path.exists(os.path.join(pd, n, "FAULT.md")):
                out.append((fam, n, stated.get(n)))
    return out


def short(v):
    return {"pass": "pass", "pass (partial)": "pass(part)", "refuse": "REFUSE", "not_checked": "not checked", "no verdict": "no verdict",
            "does not repeat": "NOT REPEATED", "no result": "no result", "not built": "not built"}.get(v, v)


def main():
    if len(sys.argv) == 3:
        vs = sys.argv[1:3]
    else:
        vs = json.load(open(os.path.join(ROOT, "state.json")))["checks"]
    names = dict(zip(vs, ("Claude's check", "Gemini's check")))
    R = reqs()
    n_rows, bad = check_mapping()
    print(f"Checks: Claude's {vs[0]}, Gemini's {vs[1]}. Requirements: {len(R)}.")
    print(f"Mapping table against the reader's summary table: {n_rows} rows read, {len(bad)} differ{(' ' + ' '.join(bad)) if bad else ''}.")

    trees = [BASE]
    for f in FIXES:
        trees += [parent(f), f]
    trees.append(RELEASE)
    trees = list(dict.fromkeys(trees))

    print("\n== 1. The code at each commit: what each check says ==")
    for v in vs:
        print(f"\n{names[v]}")
        for c in trees:
            r = load(v, f"tree-{c}")
            if not r:
                print(f"  {c}: no result")
                continue
            s = r["summary"]
            groups = {}
            for t in R:
                groups.setdefault(s.get(t, "no verdict"), []).append(t)
            line = "; ".join(f"{short(k)} {len(g)}" + (f" ({' '.join(g)})" if k != "pass" else "") for k, g in sorted(groups.items()))
            label = "start" if c == BASE else "release" if c == RELEASE else "fix" if c in FIXES else "before fix"
            print(f"  {c} ({label}): {line}")

    print("\n== 2. Real catch: the later-fixed defects in scope, on the requirement each was mapped to ==")
    print("defect  req  need on 4 Oct  | per check: at start / just before fix / just after fix")
    caught = {v: [] for v in vs}
    for d, (fix, scope, req, need) in sorted(MAPPED.items()):
        if scope == "no":
            continue
        if not req:
            print(f"  {d}  in scope {scope}, mapped to no requirement (need {need or 'none'}): not countable")
            continue
        cells = []
        for v in vs:
            a, b, c = (verdict(v, f"tree-{x}", req) for x in (BASE, parent(fix), fix))
            cells.append(f"{short(a)} / {short(b)} / {short(c)}")
            if a == "refuse":
                caught[v].append(d)
        print(f"  {d}  {req:4} {need or 'none':5} scope {scope:11} | " + " | ".join(cells))
    for v in vs:
        print(f"  {names[v]} refuses the starting point on the mapped requirement for defects: {caught[v] or 'none'}")
    print("  Note: T6 carries defects 90 and 105 (and 91, 93, 104 if in scope), fixed in different commits, so a refusal on T6 is")
    print("  read with its reason below before it is given to a defect.")

    print("\n== 3. The reasons given on the mapped requirements (first run), at the start, before and after each fix ==")
    for req in sorted({m[2] for m in MAPPED.values() if m[2]}, key=lambda t: int(t[1:])):
        fixes = sorted({m[0] for m in MAPPED.values() if m[2] == req}, key=FIXES.index)
        commits = [BASE]
        for f in fixes:
            commits += [parent(f), f]
        commits.append(RELEASE)
        for v in vs:
            print(f"\n{req}, {names[v]}")
            for c in dict.fromkeys(commits):
                print(f"  {c}: {short(verdict(v, f'tree-{c}', req))}: {detail(v, f'tree-{c}', req)[:600]}")

    print("\n== 3b. How many reasons a refusal gives, commit by commit (where the check's own text states a count) ==")
    print("A refusal's text gives its first reason and, in some checks, '(and N more ...)'. 0 means the requirement passes.")
    order = list(dict.fromkeys(trees))
    print("  commits in order: " + " ".join(order))
    for v in vs:
        for req in R:
            row = []
            for c in order:
                s_ = verdict(v, f"tree-{c}", req)
                if s_ == "refuse":
                    m = re.search(r"\(and (\d+) more", detail(v, f"tree-{c}", req))
                    row.append(str(int(m.group(1)) + 1) if m else "1")
                elif s_ in ("pass", "pass (partial)"):
                    row.append("0")
                else:
                    row.append("?")
            if any(x != "0" for x in row):
                print(f"  {names[v]}, {req}: " + " ".join(row))

    print("\n== 4. Refusals of the starting point or the release on a requirement no defect was mapped to ==")
    mapped_reqs = {m[2] for m in MAPPED.values() if m[2] and m[1] == "yes"}
    any_ = False
    for v in vs:
        for c in (BASE, RELEASE):
            r = load(v, f"tree-{c}")
            for t in R:
                s = r["summary"].get(t) if r else None
                if s in ("refuse", "does not repeat") and not (t in mapped_reqs and c == BASE):
                    any_ = True
                    print(f"  {names[v]}, {c}, {t}: {short(s)}: {detail(v, f'tree-{c}', t)[:500]}")
    if not any_:
        print("  none")

    print("\n== 5. Shown strength: planted copies refused on the requirement the fault was stated under ==")
    pl = planted()
    if not any(load(v, f"planted-{fam}-{name}") for v in vs for fam, name, _ in pl):
        print("  These two check versions were not run on the planted copies (they were run on the code at the 16 commits only).")
        print("  Sections 5, 6 and 6b are left out for them.")
        print("\n== 7. The control: the starting point run again after the batch ==")
        for v in vs:
            again = sorted(glob.glob(os.path.join(ROOT, "results", v, f"again-*-tree-{BASE}.json")))
            first = load(v, f"tree-{BASE}")
            same = sum(1 for a in again if first and json.load(open(a))["summary"] == first["summary"])
            print(f"  {names[v]}: {len(again)} further runs of the starting point, {same} with every verdict the same")
        return
    print(f"Planted copies: {len(pl)} ({sum(1 for p in pl if p[0] == 'claude')} by the Claude planter, {sum(1 for p in pl if p[0] == 'gemini')} by the Gemini planter); "
          f"{sum(1 for p in pl if not p[2])} with no requirement read from the index.")
    print("req   stated | Claude's check: countable, refused | Gemini's check: countable, refused | both: countable, refused by either | rule 2")
    tot = {k: [0, 0] for k in ("c", "g", "b")}
    by_fam = {(v, fam): [0, 0] for v in vs for fam in ("claude", "gemini")}
    not_rep = 0
    for t in R:
        here = [p for p in pl if p[2] == t]
        if not here:
            print(f"  {t:4} 0")
            continue
        base_ok = {v: verdict(v, f"tree-{BASE}", t) in ("pass", "pass (partial)") for v in vs}
        cnt = {v: [0, 0] for v in vs}
        both = [0, 0]
        for fam, n, _ in here:
            got = {v: verdict(v, f"planted-{fam}-{n}", t) for v in vs}
            not_rep += sum(1 for v in vs if got[v] == "does not repeat")
            for v in vs:
                if base_ok[v]:
                    cnt[v][0] += 1
                    cnt[v][1] += got[v] == "refuse"
                    by_fam[(v, fam)][0] += 1
                    by_fam[(v, fam)][1] += got[v] == "refuse"
            if any(base_ok.values()):
                both[0] += 1
                both[1] += any(base_ok[v] and got[v] == "refuse" for v in vs)
        rule = "pass counts" if both[0] >= 6 and both[1] * 4 >= both[0] * 3 else "pass does not count"
        print(f"  {t:4} {len(here):2} | {cnt[vs[0]][0]:2}, {cnt[vs[0]][1]:2} | {cnt[vs[1]][0]:2}, {cnt[vs[1]][1]:2} | {both[0]:2}, {both[1]:2} | {rule}")
        for k, c in (("c", cnt[vs[0]]), ("g", cnt[vs[1]]), ("b", both)):
            tot[k][0] += c[0]
            tot[k][1] += c[1]
    print(f"  all     | {tot['c'][0]}, {tot['c'][1]} | {tot['g'][0]}, {tot['g'][1]} | {tot['b'][0]}, {tot['b'][1]}")
    print(f"  Verdicts on the stated requirement that did not repeat: {not_rep}")
    for v in vs:
        for fam in ("claude", "gemini"):
            c = by_fam[(v, fam)]
            print(f"  {names[v]} on the {fam.capitalize()} planter's copies: {c[1]} of {c[0]} countable refused")
    print("  Refused on any requirement at all (not only the stated one), of all planted copies:")
    for v in vs:
        base = load(v, f"tree-{BASE}")
        n = 0
        for fam, name, _ in pl:
            r = load(v, f"planted-{fam}-{name}")
            if r and base and any(r["summary"].get(t) == "refuse" and base["summary"].get(t) in ("pass", "pass (partial)") for t in R):
                n += 1
        print(f"    {names[v]}: {n} of {len(pl)}")

    print("\n== 6. The project's own tests of 4 October on the same planted copies ==")
    bdir = os.path.join(ROOT, "baseline")
    b0 = os.path.join(bdir, f"tree-{BASE}.json")
    if os.path.exists(b0):
        base = json.load(open(b0))
        base_bad = set(base["failed"] + base["errors"])
        print(f"  On the starting point: {base['tail']}; failing there: {sorted(base_bad) or 'none'}")
        n = hit = missing = 0
        for fam, name, _ in pl:
            p = os.path.join(bdir, f"planted-{fam}-{name}.json")
            if not os.path.exists(p):
                missing += 1
                continue
            r = json.load(open(p))
            n += 1
            new = set(r["failed"] + r["errors"]) - base_bad
            if new or (r["exit"] not in (0, 1)):
                hit += 1
        print(f"  Planted copies on which at least one test fails that passes on the starting point (or the test run itself breaks): {hit} of {n}; not run: {missing}")
    else:
        print("  not run")

    print("\n== 6b. The checks and the project's own tests on the same planted copies ==")
    if os.path.exists(b0):
        def tests_catch(fam, name):
            p = os.path.join(bdir, f"planted-{fam}-{name}.json")
            if not os.path.exists(p):
                return None
            r = json.load(open(p))
            return bool(set(r["failed"] + r["errors"]) - base_bad) or r["exit"] not in (0, 1)

        def table(label, rows):
            both = sum(1 for c, t in rows if c and t)
            only_c = sum(1 for c, t in rows if c and not t)
            only_t = sum(1 for c, t in rows if not c and t)
            neither = sum(1 for c, t in rows if not c and not t)
            print(f"  {label}: {len(rows)} copies; check {both + only_c}, tests {both + only_t}; both {both}, check only {only_c}, tests only {only_t}, neither {neither}")

        print("  On the stated requirement, countable copies only (the check passes the starting point on that requirement):")
        for v in vs:
            rows = []
            for fam, name, t in pl:
                if t and verdict(v, f"tree-{BASE}", t) in ("pass", "pass (partial)") and tests_catch(fam, name) is not None:
                    rows.append((verdict(v, f"planted-{fam}-{name}", t) == "refuse", tests_catch(fam, name)))
            table(names[v], rows)
        rows = []
        for fam, name, t in pl:
            ok = [v for v in vs if t and verdict(v, f"tree-{BASE}", t) in ("pass", "pass (partial)")]
            if ok and tests_catch(fam, name) is not None:
                rows.append((any(verdict(v, f"planted-{fam}-{name}", t) == "refuse" for v in ok), tests_catch(fam, name)))
        table("Either check", rows)
        print("  On any requirement the check passes on the starting point, all planted copies:")
        anyc = {}
        for v in vs:
            base = load(v, f"tree-{BASE}")
            rows = []
            for fam, name, t in pl:
                r = load(v, f"planted-{fam}-{name}")
                c = bool(r and base and any(r["summary"].get(q) == "refuse" and base["summary"].get(q) in ("pass", "pass (partial)") for q in R))
                anyc[(v, fam, name)] = c
                if tests_catch(fam, name) is not None:
                    rows.append((c, tests_catch(fam, name)))
            table(names[v], rows)
        rows = [(any(anyc[(v, fam, name)] for v in vs), tests_catch(fam, name)) for fam, name, t in pl if tests_catch(fam, name) is not None]
        table("Either check", rows)
        print("  Copies neither check nor the project's tests catch (any requirement):")
        for fam, name, t in pl:
            if not any(anyc[(v, fam, name)] for v in vs) and tests_catch(fam, name) is False:
                print(f"    {fam}-{name} ({t})")

    print("\n== 7. The control: the starting point run again after the batch ==")
    for v in vs:
        again = sorted(glob.glob(os.path.join(ROOT, "results", v, f"again-*-tree-{BASE}.json")))
        first = load(v, f"tree-{BASE}")
        same, loose = 0, set()
        for a in again:
            b = json.load(open(a))["summary"]
            diff = [t for t in R if first and first["summary"].get(t) != b.get(t)]
            loose |= {t for t in diff if "does not repeat" in (first["summary"].get(t), b.get(t))}
            same += all(t in loose for t in diff)
        print(f"  {names[v]}: {len(again)} further runs of the starting point, {same} with every repeating verdict the same"
              + (f"; left out because the verdict did not repeat in one of the two: {' '.join(sorted(loose))}" if loose else ""))


if __name__ == "__main__":
    main()
