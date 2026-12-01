---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component A, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the check

The intent is in `inbox/intent.md`. Read all of it first. `inbox/hal.h` is the file its section "The interface" shows, as a file. You are building the check that decides whether a piece of work meets the intent's requirements. You will not be given the work.

**How the check meets the work.** The check owns the device's world: the simulated flash, the serial line, the clock, power. You write that world as C code, and the work is built against it:

- `check/hal/`: C files that provide every function of `hal.h` and the program's `main`, which calls `device_main`. Whoever runs the check copies this folder next to the work and builds the work with `make pc HAL=<that copy>`, which gives one program. You decide how your `hal` code and your `run-check` talk to each other (arguments, environment, files in the scratch folder, file descriptors), and how the simulated flash is kept from one start to the next.
- `check/run-check`, a Python 3 program using only the standard library, called as `run-check PROGRAM SCRATCH_DIR`. PROGRAM is the program built from the work and your `hal`. Start it as often as you like. `SCRATCH_DIR` is an empty folder you may use, except two files that whoever runs the check puts there before it starts: `build.log`, all that the build printed, and `build.exit`, its exit code.
- `run-check` prints one line of JSON for each requirement, A1 to A26: `{"req": "A5", "verdict": "pass", "detail": ""}`. The verdict is `pass` or `refuse`. For a refusal, `detail` says exactly what was done, what the intent asks for, and what came back. `not_checked` is allowed only for a requirement that cannot be shown at all this way, and `detail` then says why. The detail is never shown to the producer.

**What to check, and how.**

- A requirement is checked as fully as the intent allows. Do not pass a requirement because one easy case worked. Power is lost "at any moment": your `hal` can stop the program at any point it chooses, including part way through a program or an erase, and leave the flash as the intent says a cut leaves it.
- The same program must get the same verdicts every time. No randomness without a fixed seed. The simulated clock is yours, so time can be exact.
- If the program crashes, hangs, answers late or prints nonsense, that is a finding against it: refuse the requirement you were checking, say what was done and how long you waited, and go on. Give every wait a time limit. Never skip a requirement because the program was slow or silent. The whole run on one program must end within fifteen minutes.

**Also write `check/COVERS.md`**: for each requirement, what your check looks at, and a plain account of what it does not look at.

**If a part of the intent cannot be built from**, do not guess in silence. Write a claim in `check/CLAIMS.md`: the part, why, and what you assumed so that you could go on.

**You have no work to try the check on.** You may write a throwaway work of your own to try it, in a folder `scratch/`. It is not part of the check and is not kept.
