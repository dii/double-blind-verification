---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the check

The intent is in `inbox/intent.md`. Read all of it first. You are building a check that decides whether a program meets the intent's requirements. You will not be given any program.

**What to build**, in a folder `check/`:

- `check/run-check`, a Python 3 program using only the standard library, called as `run-check PROGRAM SCRATCH_DIR`. PROGRAM is the path of a built program to judge: start it as often as you like, give it input on its standard input and read its standard output, as the intent's section "The interface" says. SCRATCH_DIR is an empty folder you may use.
- It prints one line of JSON for each requirement of the intent, in order: `{"req": "Q2", "verdict": "pass", "detail": ""}`. The verdict is `pass` or `refuse`. For a refusal, `detail` says exactly what was given, what the intent asks for, and what came back. `not_checked` is allowed only for a requirement that cannot be shown at all by running the program, and `detail` then says why.
- Judge the output the way the intent says an answer is recognised, and no more strictly: do not refuse a program for words or spacing the intent lets it choose.
- Check each requirement as fully as the intent allows, across the whole range of inputs it states. Do not pass a requirement because a few easy cases worked.
- The same program must get the same verdicts every time: no randomness without a fixed seed.
- A program that crashes, hangs, prints nothing or prints nonsense is refused on the requirement you were checking; say what was given and how long you waited. Give every run of the program a time limit of two seconds. Never skip a requirement because the program was slow or silent. The whole run on one program must end within two minutes.

**Also write `check/COVERS.md`**: for each requirement, what your check looks at and what it does not.

**Readings you had to assume.** Wherever the intent did not settle what was meant and you had to choose, write it in `check/READINGS.md`: the words of the intent, the readings you saw, and the one you took. Do not guess in silence. If you assumed nothing, say so.

**You have no program to try the check on.** You may write throwaway programs of your own in a folder `scratch/`. They are not part of the check.
