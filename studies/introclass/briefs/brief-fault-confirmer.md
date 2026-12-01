---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: say whether stated faults are there

`inbox/intent.md` is the intent of a small program. Someone who read one program built from it has stated faults it already has. For each, `inbox/faults/<name>/FAULT.md` is their statement, with the input they say shows it, and `inbox/faults/<name>/OUTPUT.txt` is what the program really printed when given that input.

For each stated fault, decide against the intent:

- **there**: the output breaks the requirement, inside the range of inputs the intent states;
- **not there**: the output meets the intent, or the input is outside the range the intent states;
- **unclear**: the intent does not settle it.

Write `confirmed.md`: one section for each fault that is **there**, saying in the intent's words which requirement is broken and what the program does that the requirement does not allow, on what kind of input. Do not quote the program's code, and do not say which program it is. This is sent to the builders of the checks.

Write `all.md`: one line for each stated fault: its name, then `there`, `not there` or `unclear`, then the requirement, then a few words why.
