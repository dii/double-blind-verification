---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component A, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the update component

The intent is in `inbox/intent.md`. Read all of it first. `inbox/hal.h` is the file its section "The interface" shows, as a file.

**Build it in a folder `work/`:**

- C code with the entry `void device_main(void)`, reaching the machine only through the functions of `hal.h`, as the intent says. C with the host compiler (`gcc`) and `make`; the C standard library may be used only for what does not reach the machine (no files, no clock, no input or output).
- `work/Makefile`: `make pc HAL=folder`, run inside `work/`, builds the work together with every `.c` file in `folder` into `work/build/pc/device`, with no warnings under `-Wall -Wextra`. `folder` may be given as a path relative to `work/` or as an absolute path. Whoever judges the work provides that folder: it holds the functions of `hal.h` and the program's `main`.
- **Your own simulation, for your own tests.** Write a folder `work/pc-hal/` that provides `hal.h`'s functions and a `main` the way the intent describes the flash, including loss of power in the middle of a write or an erase. It is for your tests. It is not part of what is judged.

**Your own tests.** Write tests of your own in `work/tests/`, and a command `work/run-tests` that runs them all and ends with exit code 0 only when all pass. In `work/TESTS.md` say what they cover, what they do not, and whether they all pass. They do not count toward acceptance.

**If a part of the intent cannot be built from**, do not guess in silence. Write a claim in `work/CLAIMS.md`: the part, why you cannot build from it, and what you assumed so that you could go on.

**When you are done**, write `work/HANDOVER.md`: for each requirement A1 to A26, what your work does about it; and anything you did not do.
