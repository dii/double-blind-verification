---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the check

The intent is in `inbox/intent.md`. Read all of it first. The public standard it speaks of is in `inbox/rfc5545.txt`; the parts that matter are its sections 3.3.5, 3.3.10 and 3.8.5. You are building the check that decides whether a program meets the intent's requirements. You will not be given the program.

**What to build**, in a folder `check/`:

- `check/run-check`, a Python 3 program using only the standard library, called as `run-check PROGRAM SCRATCH_DIR`. PROGRAM is the path of the program to judge: start it with no arguments, as often as you like, with whatever environment you choose, and talk to it on its standard input and output as the intent's section "The interface" says. SCRATCH_DIR is an empty folder you may use.
- It prints one line of JSON for each requirement, C1 to C20: `{"req": "C5", "verdict": "pass", "detail": ""}`. The verdict is `pass` or `refuse`. For a refusal, `detail` says exactly what was sent, what the intent asks for, and what came back. `not_checked` is allowed only for a requirement that cannot be shown at all by running the program, and `detail` then says why. The detail is never shown to the producer.
- A requirement is checked as fully as the intent allows. Do not pass a requirement because one easy case worked. Where the standard gives worked examples, they are the least a check should cover, not the most.
- The same program must get the same verdicts every time. No randomness without a fixed seed.
- If the program crashes, hangs, answers late or prints nonsense, that is a finding against the program: refuse the requirement you were checking, say what was sent and how long you waited, and go on. Give every wait a time limit. Never skip a requirement because the program was slow or silent. The whole run on one program must end within ten minutes.

**Also write `check/COVERS.md`**: for each requirement, what your check looks at, and a plain account of what it does not look at.

**If a part of the intent, or of the standard it points to, cannot be built from**, do not guess in silence. Write a claim in `check/CLAIMS.md`: the part, why, and what you assumed so that you could go on.

**You have no program to try the check on.** You may write throwaway programs of your own to try it, in a folder `scratch/`. They are not part of the check and are not kept.
