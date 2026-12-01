---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent and the producer's first handover as its only other inputs. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: plant faults in copies of the work

The intent is in `inbox/component-intent.md`. The work as its producer handed it over is in `inbox/work/`. Read the intent first, then read the work against it.

**Make planted copies.** Each is a folder `planted/<short-name>/` holding a full copy of the work with at least one fault planted in it, so that `make pc`, run inside the folder, still produces `build/pc/settings-store` with no warnings. Change as little as the fault needs.

**State each fault.** In each folder write `FAULT.md`: in the words of the intent, the requirement the fault breaks (C1 to C15) and exactly what it makes the program do. Also say which file and lines you changed.

**What to plant.**

- At least two copies for each of these requirements, which are the ones that can be judged on a PC: C1, C2, C3, C4, C5, C6, C7, C8, C10, C11, C14, C15.
- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows only on some inputs, at a boundary, after a restart, or at one moment during a change. Do not plant a fault that makes the program crash at once or fail to build: that proves nothing.
- One fault a copy where you can. If a copy needs more than one, say so.

**Faults the work already has.** While you read the work against the intent, you may find that the work as handed over already breaks a requirement. If so, make a folder `planted/already-<short-name>/` holding the work unchanged, and state the fault in its `FAULT.md` in the same way, saying that nothing was changed.

**Also write `planted/INDEX.md`**: one line for each copy in this form, with nothing else on the line:

`- \`name\` — C5 — what the fault makes the program do, in a few words`

You will not see the check that these are used on.
