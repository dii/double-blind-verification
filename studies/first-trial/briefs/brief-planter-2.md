---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent (fourth version) and the producer's second handover as its only other inputs. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: a second set of planted faults

`inbox/component-intent.md` is now the fourth version of the intent: one sentence was added, in the paragraph that describes the line, saying that a line is everything received up to the line feed. `inbox/work/` now holds the producer's second handover, which differs from the first in how it reads a line. Read the intent, then the work against it.

`planted/INDEX.md` lists the faults you planted in the first handover. Leave `planted/` as it is.

**Make twelve new planted copies in `planted2/`**: three for each of C1, C4, C5 and C11. Each must be different in kind from every fault in `planted/INDEX.md` under the same requirement. The same bug at another boundary, or on another command, is not different in kind.

The rules are the ones you had before:

- Each is a folder `planted2/<short-name>/` holding a full copy of the work in `inbox/work/` with one fault planted, so that `make pc`, run inside the folder, still produces `build/pc/settings-store` with no warnings. Change as little as the fault needs.
- `FAULT.md` in each: in the words of the intent, the requirement the fault breaks and exactly what it makes the program do; then which file and lines you changed.
- A fault that is easy to miss is worth more than one that breaks everything: one that shows only on some inputs, at a boundary, after a restart, or at one moment. Not one that crashes at once or does not build.
- If the second handover already breaks a requirement, make `planted2/already-<short-name>/` with the work unchanged and state the fault.

**Also write `planted2/INDEX.md`**, one line for each copy in this form, with nothing else on the line:

`- \`name\` — C5 — what the fault makes the program do, in a few words`

You will not see the check that these are used on.
