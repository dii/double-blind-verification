---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: make wrong versions of the program

The intent is in `inbox/intent.md`. Read all of it first. The public standard it speaks of is in `inbox/rfc5545.txt`; the parts that matter are its sections 3.3.5, 3.3.10 and 3.8.5.

A test suite for this program is being tried out. To see whether it can tell a wrong program from a right one, wrong ones are needed. You make them. You will not see the test suite or the real program.

**First** write a version that is as right as you can make it, in `base/occur`: an executable Python 3 program that starts with `#!/usr/bin/env python3`, standard library only, behaving as the intent's section "The interface" says. Try it yourself.

**Then make wrong versions.** Each is a folder `wrong/<short-name>/` holding a full copy of your base with one fault put in on purpose, so that `wrong/<short-name>/occur` runs. Each folder also holds `FAULT.md`: in the words of the intent, the one requirement the fault breaks (C1 to C20) and exactly what it makes the program answer, with one request that shows it. One short paragraph.

**What to make.** Two wrong versions for each requirement C1 to C20, forty in all, different in kind from each other.

- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows on a few dates only: when clocks change, at the end of a month, in a leap year, at a boundary of a number, on one combination of rule parts.
- One fault in each version. Apart from it, the version answers as your base does.
- No fault that makes the program fail to start.

**Also write `wrong/INDEX.md`**: one line for each version in this form, with nothing else on the line:

`- \`short-name\` — C5 — what the fault makes the program answer, in a few words`
