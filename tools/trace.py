#!/usr/bin/env python3
"""Make the trace from needs to requirements to decisions a thing a machine checks, and show it.

Each system or component folder under docs/ keeps one file per kind of item (needs.md, non-goals.md,
requirements.md, and decisions.md, whose items are D in the method and P in a project), each item under a heading that
starts with its ID, numbered from 1 within the folder. A requirement names the needs it serves, and a decision the
requirements it serves, on a line beginning "Serves". The files are read one at a time on a phone or
a web page, so the side-by-side view is generated: trace.md in each folder, written by this script
and never edited by hand.

verify fails a commit when a "Serves" line names an ID that does not exist, when a requirement
serves no need, when an ID appears twice, when a link to a heading in another file points nowhere,
or when trace.md is not what this script would write now.

Usage:  trace.py verify          # every folder (pre-commit)
        trace.py write           # regenerate every folder's trace.md
"""
import os
import re
import subprocess
import sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True).stdout.strip()
KINDS = [("needs.md", "SN"), ("non-goals.md", "NG"), ("requirements.md", "R"),
         ("decisions.md", "D"), ("decisions.md", "P")]  # one file; the prefix differs by folder
HEADING = re.compile(r"^(#{2,4})\s+(.+?)\s*$", re.M)
ITEM = re.compile(r"^(SN|NG|R|D|P)(\d+)\b\s*(.*)$")
SERVES = re.compile(r"Serves\b(.*)")
LINK = re.compile(r"\]\(([a-z0-9\-]+\.md)#([^)\s]+)\)")
FM = re.compile(r"\A---\n.*?\n---\n", re.S)


def staged_or_disk(path, staged=True):
    """What will be committed if the file is tracked, else the working copy. write reads the working
    copy, so that it can be run before staging; verify reads what will be committed."""
    if not staged:
        return open(path, encoding="utf-8").read() if os.path.exists(path) else None
    rel = os.path.relpath(path, ROOT)
    out = subprocess.run(["git", "show", f":{rel}"], capture_output=True, text=True, cwd=ROOT)
    if out.returncode == 0:
        return out.stdout
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None


def slug(heading):
    """GitHub's anchor for a heading: lower case, punctuation dropped, spaces to hyphens."""
    s = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return s.replace(" ", "-")


def items(text, prefix):
    """(id, title, body) for each item heading of this kind, in file order."""
    body = FM.sub("", text, count=1)
    heads = list(HEADING.finditer(body))
    found = []
    for i, h in enumerate(heads):
        m = ITEM.match(h.group(2))
        if not m or m.group(1) != prefix:
            continue
        end = heads[i + 1].start() if i + 1 < len(heads) else len(body)
        found.append((m.group(1) + m.group(2), m.group(3).strip(), body[h.end():end].strip(), slug(h.group(2))))
    return found


def serves(body, prefix):
    ids = []
    for line in body.splitlines():
        m = SERVES.search(line)
        if m:
            ids += re.findall(rf"\b{prefix}\d+\b", m.group(1))
    return ids


def first_sentence(text):
    text = re.sub(r"\s+", " ", text.split("\n\n")[0]).strip()
    text = re.sub(r"\*Serves.*$", "", text).strip()
    return text


def load(folder, staged=True):
    data, texts = {}, {}
    for name, prefix in KINDS:
        text = staged_or_disk(os.path.join(ROOT, folder, name), staged)
        if text is not None:
            texts[name] = text
            data[prefix] = items(text, prefix)
    return data, texts


def check(folder, data, texts):
    problems = []
    ids = {}
    for prefix, rows in data.items():
        for item_id, _, _, _ in rows:
            if item_id in ids:
                problems.append(f"{folder}: {item_id} appears twice")
            ids[item_id] = prefix
    for item_id, _, body, _ in data.get("R", []):
        named = serves(body, "SN")
        if not named:
            problems.append(f"{folder}/requirements.md: {item_id} names no need it serves")
        for n in named:
            if n not in ids:
                problems.append(f"{folder}/requirements.md: {item_id} serves {n}, which does not exist")
    for prefix, name in (("D", "decisions.md"), ("P", "decisions.md")):
        for item_id, _, body, _ in data.get(prefix, []):
            for r in serves(body, "R"):
                if r not in ids:
                    problems.append(f"{folder}/{name}: {item_id} serves {r}, which does not exist")
    # A design written in views carries a diagram for each view, as part of the design (owner, 2026-11-27).
    views = re.split(r"^## (View \d+\b[^\n]*)\n", FM.sub("", texts.get("decisions.md", ""), count=1), flags=re.M)
    for title, body in zip(views[1::2], views[2::2]):
        body = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]
        blocks = re.findall(r"^```mermaid\n(.*?)^```", body, re.M | re.S)
        if not any(b.strip() for b in blocks):
            problems.append(f"{folder}/decisions.md: {title.strip()} has no diagram; each view carries one")
        for b in blocks:
            # Boxed HTML labels are cut off by viewers that measure text with other fonts (owner, 2026-11-29).
            if '"htmlLabels": false' not in b.split("\n", 1)[0]:
                problems.append(f"{folder}/decisions.md: a diagram under {title.strip()} does not turn off HTML labels in its first line")
        if re.search(r"<img |!\[[^\]]*\]\([^)]*\.(png|svg|jpg)\)", body):
            problems.append(f"{folder}/decisions.md: {title.strip()} shows a picture file; diagrams are Mermaid text in the file")
    overview = staged_or_disk(os.path.join(ROOT, folder, "overview.md"))
    if overview:
        design = set(re.findall(r"^```mermaid\n(.*?)^```", texts.get("decisions.md", ""), re.M | re.S))
        for b in re.findall(r"^```mermaid\n(.*?)^```", overview, re.M | re.S):
            if b not in design:
                problems.append(f"{folder}/overview.md: a diagram differs from every diagram of the design; copy it from decisions.md")
    anchors = {name: {slug(h.group(2)) for h in HEADING.finditer(t)} for name, t in texts.items()}
    for name, text in texts.items():
        for target, anchor in LINK.findall(text):
            if target in anchors and anchor not in anchors[target]:
                problems.append(f"{folder}/{name}: link to {target}#{anchor} points at no heading")
    return problems


def render(folder, data):
    needs, reqs, ngs = data.get("SN", []), data.get("R", []), data.get("NG", [])
    decisions = data.get("D", []) + data.get("P", [])
    home = lambda row: "decisions.md"
    served_by = {n[0]: [] for n in needs}
    need_anchor = {n[0]: n[3] for n in needs}
    for r in reqs:
        for n in serves(r[2], "SN"):
            served_by.setdefault(n, []).append(r)
    r_by_d = {r[0]: [] for r in reqs}
    for d in decisions:
        for r in serves(d[2], "R"):
            r_by_d.setdefault(r, []).append(d)
    link = lambda name, row: f"[{row[0]}]({name}#{row[3]})"
    out = ["---", "kind: record", "status: generated",
           f"standing: \"Generated by tools/trace.py from the files in {folder}/; never edited by hand, and checked "
           f"by the pre-commit hook to match what the script writes. Shows, side by side, which requirements serve each "
           f"need and which decisions serve each requirement. Binds nothing; the files it is generated from do.\"",
           "---", "", f"# Trace: {folder}", "",
           "Generated by `tools/trace.py`; do not edit. Each ID links to its item.", "",
           "## Needs and the requirements that serve them", "",
           "| Need | Served by | Title |", "| --- | --- | --- |"]
    for n in needs:
        by = ", ".join(link("requirements.md", r) for r in served_by.get(n[0], [])) or "**none yet**"
        out.append(f"| {link('needs.md', n)} | {by} | {n[1] or first_sentence(n[2])} |")
    out += ["", "## Requirements, the needs they serve, and the decisions that serve them", "",
            "| Requirement | Serves | Served by | Title |", "| --- | --- | --- | --- |"]
    for r in reqs:
        sn = ", ".join(f"[{n}](needs.md#{need_anchor.get(n, n.lower())})" for n in serves(r[2], "SN"))
        by = ", ".join(link(home(d), d) for d in r_by_d.get(r[0], [])) or "**none yet**"
        out.append(f"| {link('requirements.md', r)} | {sn} | {by} | {r[1]} |")
    out += ["", "## Decisions that name no requirement yet", ""]
    loose = [d for d in decisions if not serves(d[2], "R")]
    out += [f"- {link(home(d), d)} {d[1]}" for d in loose] or ["None."]
    out += ["", "## Non-goals", "", "Bind like requirements; nothing traces to them.", ""]
    out += [f"- {link('non-goals.md', g)} {g[1]}" for g in ngs] or ["None stated yet."]
    return "\n".join(out) + "\n"


def folders():
    listing = subprocess.run(["git", "ls-files", "-z", "--", "docs/*/needs.md", "docs/*/requirements.md"],
                             capture_output=True, text=True, cwd=ROOT).stdout
    return sorted({os.path.dirname(p) for p in listing.split("\0") if p})


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("verify", "write"):
        sys.exit(__doc__)
    problems = []
    for folder in folders():
        data, texts = load(folder, staged=sys.argv[1] == "verify")
        problems += check(folder, data, texts)
        want = render(folder, data)
        path = os.path.join(ROOT, folder, "trace.md")
        if sys.argv[1] == "write":
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(want)
            print(f"trace: wrote {folder}/trace.md")
        elif staged_or_disk(path) != want:
            problems.append(f"{folder}/trace.md is not what tools/trace.py writes now; run tools/trace.py write and stage it")
    if problems:
        print("trace: the trace does not hold.\n", file=sys.stderr)
        for p in problems:
            print(f"  {p}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
