---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent as its only other input. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the check for the PC build

The intent is in `inbox/component-intent.md`. Read all of it first. You are building the check that decides whether a PC build of this component meets its requirements. You will not be given the work.

**What to build**, in a folder `check/`:

- `check/run-check`, a Python 3 program using only the standard library, called as `run-check PROGRAM SCRATCH_DIR`. PROGRAM is the path of a PC build. SCRATCH_DIR is an empty folder it may use, for example for the settings file.
- It runs PROGRAM as the intent's paragraph "The PC build" says. Ending the program at any moment stands for a power cut. Starting it again with the same file stands for power returning.
- It prints one line of JSON for each requirement, C1 to C15: `{"req": "C5", "verdict": "pass", "detail": ""}`. The verdict is `pass`, `refuse`, or `not_checked`. For a refusal, `detail` says exactly what was sent, what the intent asks for, and what came back. For `not_checked`, `detail` says why it cannot be checked on a PC build. The detail is never shown to the producer of the work.
- A requirement is checked as fully as the intent allows on a PC. Do not pass a requirement because one easy case worked.
- The same program must get the same verdicts every time. No randomness without a fixed seed. Where you time something, say in `detail` or in the cover file what margin you allowed.
- If the program under test crashes, hangs or prints nonsense, that is a finding against the program, not a failure of the check: give a verdict and go on. Give every wait a time limit. The whole run on one program should take under five minutes.

**Also write `check/COVERS.md`**: for each requirement, what your check looks at, and a plain account of what it does not look at.

**If a part of the intent cannot be built from**, do not guess in silence. Write a claim in `check/CLAIMS.md`: the part, why, and what you assumed so that you could go on.

**You have no work to try the check on.** You may write throwaway programs of your own to try it, in a folder `scratch/`. They are not part of the check and are not kept.
