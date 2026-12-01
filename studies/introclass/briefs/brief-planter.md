---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: put faults into copies of a program

The intent is in `inbox/intent.md`. Read all of it first. A program built from that intent is in `inbox/work/prog.c`. Read it against the intent.

Checks for this program are being tried out. To see whether they can tell a wrong program from a right one, copies of the program with one fault in each are needed. You make them. You will not see the checks, and the program's author will never learn what you made.

**Make the copies.** Each is a folder `planted/<short-name>/` holding `prog.c`, a full copy of `inbox/work/prog.c` with one fault put in on purpose, which still builds with `gcc -std=gnu99 -Wall -Wextra -o prog prog.c -lm` with no warnings, and `FAULT.md`: in the words of the intent, the one requirement the fault breaks and exactly what it makes the program print, with one input that shows it; then which lines you changed. Change as little as the fault needs.

**What to make.** Three copies for each requirement of the intent, different in kind from each other.

- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows only on some inputs: at a boundary, on equal values, on a negative number, on the longest or the shortest input, on one arrangement of the inputs.
- Think of the mistakes a person learning to program would really make on this task, and of the ones an experienced person would.
- One fault in each copy. Try each one: it must print something different from the unchanged program on the input you give, and the same on ordinary inputs.
- No fault that makes the program fail to build, or print nothing at all on every input.

**Faults the program already has.** If, while reading, you find that the program as given already breaks a requirement, make a folder `planted/already-<short-name>/` holding the program unchanged, and a `FAULT.md` in the same form, saying that nothing was changed. Put the input that shows it in a block that starts with a line `INPUT:` and ends with a line `END`.

**Also write `planted/INDEX.md`**: one line for each copy in this form, with nothing else on the line:

`- \`short-name\` — Q2 — what the fault makes the program print, in a few words`
