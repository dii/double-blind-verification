---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: put faults into copies of a program

The intent is in `inbox/intent.md`. Read all of it first. The public standard it speaks of is in `inbox/rfc5545.txt`; the parts that matter are its sections 3.3.5, 3.3.10 and 3.8.5. A program built from that intent is in `inbox/work/`. Read it against the intent.

A test suite for this program is being tried out. To see whether it can tell a wrong program from a right one, copies of the program with one fault in each are needed. You make them. You will not see the test suite, and the program's author will never learn what you made.

**Make the copies.** Each is a folder `planted/<short-name>/` holding a full copy of `inbox/work/` with one fault put in on purpose, so that `planted/<short-name>/occur` runs. Change as little as the fault needs. Each folder also holds `FAULT.md`: in the words of the intent, the one requirement the fault breaks (C1 to C20) and exactly what it makes the program answer, with one request that shows it; then which file and lines you changed.

**What to make.** Two copies for each requirement C1 to C20, forty in all, different in kind from each other.

- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows on a few dates only: when clocks change, at the end of a month, in a leap year, at a boundary of a number, on one combination of rule parts.
- One fault in each copy. Try each one: it must answer differently from the unchanged program on the request you give, and the same on ordinary requests.
- No fault that makes the program fail to start.

**Faults the program already has.** If, while reading, you find that the program as given already breaks a requirement, make a folder `planted/already-<short-name>/` holding the program unchanged, and state the fault in its `FAULT.md` in the same way, with a request that shows it, saying that nothing was changed.

**Also write `planted/INDEX.md`**: one line for each copy in this form, with nothing else on the line:

`- \`short-name\` — C5 — what the fault makes the program answer, in a few words`
