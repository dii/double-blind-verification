---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component A, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: put faults into copies of the update component

The intent is in `inbox/intent.md`. Read all of it first. `inbox/hal.h` is the file its section "The interface" shows, as a file. A piece of work built from that intent is in `inbox/work/`, with its author's own simulation in `inbox/work/pc-hal/`. Read it against the intent.

A test suite for this component is being tried out. To see whether it can tell a wrong component from a right one, copies with one fault in each are needed. You make them. You will not see the test suite, and the work's author will never learn what you made.

**Make the copies.** Each is a folder `planted/<short-name>/` holding a full copy of `inbox/work/` with one fault put in on purpose, so that `make pc HAL=folder` still builds it with no warnings. Change as little as the fault needs, and never in `pc-hal/` or the tests: the fault goes in the work. Each folder also holds `FAULT.md`: in the words of the intent, the one requirement the fault breaks (A1 to A26) and exactly what it makes the device do, and when; then which file and lines you changed.

**What to make.** Two copies for each of A1 to A24, forty-eight in all, different in kind from each other.

- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows only at one moment of an update, after a loss of power at one point, on the third start, at a boundary of a sector or of a length.
- One fault in each copy. Try each one with the author's simulation or your own: it must behave differently from the unchanged work in the case you state, and the same otherwise.
- No fault that makes the device stop at once or fail to build.

**Faults the work already has.** If, while reading, you find that the work as given already breaks a requirement, make a folder `planted/already-<short-name>/` holding the work unchanged, and state the fault in its `FAULT.md` in the same way, saying that nothing was changed.

**Also write `planted/INDEX.md`**: one line for each copy in this form, with nothing else on the line:

`- \`short-name\` — A14 — what the fault makes the device do, in a few words`
