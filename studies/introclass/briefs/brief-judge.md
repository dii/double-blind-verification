---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build an independent judge

`inbox/intent.md` is the intent of a small program. `inbox/reference.c` is the reference program: inside the range of inputs the intent states, what it does is what was meant. `inbox/compare.py` is the rule that recognises a right answer in an output: it finds the answer and ignores the rest.

Programs built from this intent have been judged in other ways. Your judge is a different kind of measure. You will never see the programs it judges, or any check written for them.

**What to build, in `check/`:**

- `check/reference.c`, a copy of `inbox/reference.c`, and `check/compare.py`, a copy of `inbox/compare.py` or the part of it you use.
- `check/run-check`, a Python 3 program using only the standard library, called as `run-check PROGRAM SCRATCH_DIR`. PROGRAM is the path of a built program. On its first use in a run it compiles `reference.c` into SCRATCH_DIR with `gcc`. It then gives the same inputs to PROGRAM and to the reference, and compares the two outputs by the rule of `compare.py`.
- It prints one line of JSON for each requirement of the intent, in order: `{"req": "Q2", "verdict": "pass", "detail": ""}`, with `verdict` `pass` or `refuse`. `refuse` means that on at least one input bearing on that requirement the program's answer is not the reference's. If a difference bears on no one requirement in particular, put it under the first requirement. `detail` gives the count of differing inputs and the first three.
- It writes `SCRATCH_DIR/differences.jsonl`: one line for each input on which they differ, with the input, the reference's answer and what the program printed.

**The inputs.** At least 2,000, from a fixed seed, every one inside the range of inputs the intent states, and none outside it. Cover the whole range evenly, and weight a part of them towards where mistakes hide: equal values, every ordering of the inputs, boundaries and the values either side of them, zero, negative numbers, the largest and smallest allowed, the shortest and longest allowed. A program that crashes, hangs for more than two seconds or prints nothing on an input differs on that input.

**Check your judge before you finish.** Build the reference as a program and run the judge on it: it must report no difference. Then put a few faults of your own into copies of it and see that each is reported. Keep a whole run on one program under two minutes.

**Write `check/JUDGE.md`**: what inputs it sends and how many, how it compares, and what it leaves out.
