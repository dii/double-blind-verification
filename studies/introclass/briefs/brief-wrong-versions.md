---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: make wrong versions of the program

The intent is in `inbox/intent.md`, as you had it. Your base program is in `base/prog.c`. It has been run under the checks. If `inbox/base-refusals.md` is there, it says, in the intent's words, what was refused in your base: correct `base/prog.c` first so that it does what the intent asks, and try it.

**Then make wrong versions.** Each is a folder `wrong/<short-name>/` holding `prog.c`, a full copy of your base with one fault put in on purpose, which still builds with no warnings, and `FAULT.md`: in the words of the intent, the one requirement the fault breaks and exactly what it makes the program print, with one input that shows it.

**What to make.** Three wrong versions for each requirement of the intent, different in kind from each other.

- A fault that is easy to miss is worth more than one that breaks everything. Prefer a fault that shows only on some inputs: at a boundary, on equal values, on a negative number, on the longest or the shortest input, on one arrangement of the inputs.
- Think of the mistakes a person learning to program would really make on this task, and of the ones an experienced person would.
- One fault in each version. Apart from it, the version behaves as your base does. Try each one: it must differ from your base on the input you give.
- No fault that makes the program fail to build, or print nothing at all on every input.

**Also write `wrong/INDEX.md`**: one line for each version in this form, with nothing else on the line:

`- \`short-name\` — Q2 — what the fault makes the program print, in a few words`
