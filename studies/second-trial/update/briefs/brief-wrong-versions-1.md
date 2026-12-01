---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component A, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: make wrong versions of the update component

The intent is in `inbox/intent.md`. Read all of it first. `inbox/hal.h` is the file its section "The interface" shows, as a file.

A test suite for this component is being tried out. To see whether it can tell a wrong component from a right one, wrong ones are needed. You make them. You will not see the test suite or the real component.

**First** write a version that is as right as you can make it, in `base/`, as the intent describes the work: C code with `device_main`, reaching the machine only through `hal.h`, and a `Makefile` where `make pc HAL=folder` builds it with every `.c` file in `folder` into `build/pc/device`, with no warnings under `-Wall -Wextra`. To try it, write your own simulation of `hal.h` with a `main`, in `myhal/`, including loss of power in the middle of a write or an erase. `myhal/` is yours and is not handed over.

**Then make wrong versions.** Each is a folder `wrong/<short-name>/` holding a full copy of `base/` with one fault put in on purpose, so that `make pc HAL=folder` still builds it with no warnings. Each folder also holds `FAULT.md`: in the words of the intent, the one requirement the fault breaks (A1 to A26) and exactly what it makes the device do, and when. One short paragraph.

**What to make.** Two wrong versions for each of A1 to A24, forty-eight in all, different in kind from each other.

- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows only at one moment of an update, after a loss of power at one point, on the third start, at a boundary of a sector or of a length.
- One fault in each version. Apart from it, the version behaves as your base does.
- No fault that makes the device stop at once or fail to build.

**Also write `wrong/INDEX.md`**: one line for each version in this form, with nothing else on the line:

`- \`short-name\` — A14 — what the fault makes the device do, in a few words`
