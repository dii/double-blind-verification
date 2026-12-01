#!/usr/bin/env python3
"""link_docs.py: make the method's documents traversable from one another, by relative links.

  link_docs.py write    rewrite the files in place
  link_docs.py verify   fail if a file as staged differs from what write would produce (the pre-commit hook)

Two things are written, and both are derived, so nobody maintains a link by hand:

1. A line of links under each document's title: to the other documents of the method, and inside the
   design to each of its views. It sits between two comment marks and is replaced on each run.
2. A link on every mention of an item's ID (SN3, NG2, R12, D45) in running text, to that item's heading in
   its own file. A heading, a code span, a code block and an existing link are left alone. On each run the
   links this script wrote are taken out first and written again, so a changed title cannot leave a stale one.

tools/trace.py checks that every such link points at a heading that exists.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trace as tr  # noqa: E402  (this repository's tools/trace.py)

ROOT = tr.ROOT
FOLDER = "docs/method"
HOME = {"SN": "needs.md", "NG": "non-goals.md", "R": "requirements.md", "D": "decisions.md"}
NAMES = [("README.md", "what it is"), ("overview.md", "explained"), ("needs.md", "needs"), ("non-goals.md", "non-goals"), ("requirements.md", "requirements"),
         ("decisions.md", "design"), ("trace.md", "trace")]
WHY = {"needs.md": "needs-rationale.md", "non-goals.md": "non-goals-rationale.md", "requirements.md": "requirements-rationale.md",
       "decisions.md": "decisions-rationale.md"}
FILES = [n for n, _ in NAMES if n != "trace.md"] + sorted(WHY.values())
OUTSIDE = ["docs/definitions.md", "docs/results.md", "docs/README.md"]          # these get the line of links only
NAV = re.compile(r"<!-- links:start -->\n.*?<!-- links:end -->\n\n?", re.S)
OURS = re.compile(r"\[((?:SN|NG|R|D)\d+)\]\((?:needs|non-goals|requirements|decisions)\.md#[a-z0-9_\-]+\)")
KEEP = re.compile(r"(`[^`\n]*`|!?\[[^\]\n]*\]\([^)\n]*\)|<[^>\n]+>)")
ID = re.compile(r"(?<![\w\-/#.])(SN|NG|R|D)(\d+)(?![\w\-])")


def read(rel, staged):
    return tr.staged_or_disk(os.path.join(ROOT, rel), staged)


def anchors(staged):
    out = {}
    for name, prefix in tr.KINDS:
        if prefix == "P":
            continue
        text = read(f"{FOLDER}/{name}", staged)
        for item_id, _, _, slug in tr.items(text, prefix):
            out[item_id] = f"{name}#{slug}"
    return out


def nav(rel, staged):
    here = os.path.basename(rel) if rel.startswith(FOLDER + "/") else None
    up = "" if here else "method/"
    parts = [(f"**{label}**" if name == here else f"[{label}]({up}{name})") for name, label in NAMES]
    parts.append("**definitions**" if rel == "docs/definitions.md" else f"[definitions]({'../' if here else ''}definitions.md)")
    parts.append("**results**" if rel == "docs/results.md" else f"[results]({'../' if here else ''}results.md)")
    parts.append("**all documents**" if rel == "docs/README.md" else f"[all documents]({'../' if here else ''}README.md)")
    lines = ["The method: " + " · ".join(parts)]
    if here in WHY:
        lines.append(f"Why each item is as it is: [{WHY[here]}]({WHY[here]})")
    if here in WHY.values():
        of = [k for k, v in WHY.items() if v == here][0]
        lines.append(f"The items these notes explain: [{of}]({of})")
    if here == "decisions.md":
        text = tr.FM.sub("", read(rel, staged), count=1)
        views = re.findall(r"^## (View (\d+)\. [^\n]+)$", text, re.M)
        lines.append("Views: " + " · ".join(f"[{n}. {t.split('. ', 1)[1]}](#{tr.slug(t)})" for t, n in views))
    return "<!-- links:start -->\n" + "\n\n".join(lines) + "\n<!-- links:end -->\n\n"


def link_ids(body, where):
    body = OURS.sub(r"\1", body)
    out, fenced = [], False
    for line in body.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        if fenced or line.startswith("#") or line.startswith("```") or line.startswith("<!-- links") or line.startswith("The method: "):
            out.append(line)
            continue
        parts = KEEP.split(line)
        for i in range(0, len(parts), 2):      # even parts are running text; odd parts are spans to leave alone
            parts[i] = ID.sub(lambda m: f"[{m.group(0)}]({where[m.group(0)]})" if m.group(0) in where else m.group(0), parts[i])
        out.append("".join(parts))
    return "\n".join(out)


def produce(rel, staged):
    text = read(rel, staged)
    if text is None:
        return None
    fm = tr.FM.match(text)
    head, body = (fm.group(0), text[fm.end():]) if fm else ("", text)
    body = NAV.sub("", body)
    if rel.startswith(FOLDER + "/"):
        body = link_ids(body, anchors(staged))
    m = re.search(r"^# [^\n]+\n\n?", body, re.M)
    if m:
        body = body[:m.end()].rstrip("\n") + "\n\n" + nav(rel, staged) + body[m.end():].lstrip("\n")
    return head + body


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("write", "verify"):
        sys.exit(__doc__)
    staged = sys.argv[1] == "verify"
    stale = []
    for rel in [f"{FOLDER}/{n}" for n in FILES] + OUTSIDE:
        new = produce(rel, staged)
        if new is None:
            continue
        if new != read(rel, staged):
            if staged:
                stale.append(rel)
            else:
                open(os.path.join(ROOT, rel), "w", encoding="utf-8").write(new)
                print("links: wrote", rel)
    if stale:
        print("links: these files do not carry the links tools/link_docs.py writes; run `python3 tools/link_docs.py write` and stage them:", file=sys.stderr)
        for rel in stale:
            print("  " + rel, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
