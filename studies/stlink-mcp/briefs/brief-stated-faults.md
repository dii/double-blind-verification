---
kind: record
status: current
standing: "The brief given to each check builder of the stlink-mcp study's first cut when faults have been reported in the software by someone who has seen it. Binding on those seats."
---

# Your task: faults have been reported in the software

Someone who has seen the software says it breaks the intent in the ways listed in `inbox/stated.md`. Each entry names the requirement and says what a client would see. You still do not see the software, and nobody has told you whether a report is right.

Go through `inbox/stated.md` entry by entry.

- If your check already tries exactly what the entry describes, change nothing and say so.
- If it does not, and the intent's requirement does demand what the entry says, add a test of the requirement at that point. Test the requirement as the intent words it, not the report: a piece of software that meets the requirement must still pass.
- If the intent does not demand what the entry says, change nothing and say why in one line.

Change nothing else in your check. Bring `check/COVERS.md` up to date.

Your final message: for each entry, one line: already tried, test added, or not demanded by the intent and why.
