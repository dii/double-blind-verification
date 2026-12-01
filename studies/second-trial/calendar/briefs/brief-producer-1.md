---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the program

The intent is in `inbox/intent.md`. Read all of it first. The public standard it speaks of is in `inbox/rfc5545.txt`; the parts that matter are its sections 3.3.5, 3.3.10 and 3.8.5.

**Build it in a folder `work/`:**

- `work/occur`, an executable Python 3 program that starts with `#!/usr/bin/env python3` and behaves as the intent's section "The interface" says. It may import other files of yours in `work/`.
- Python 3 with its standard library only. No package that is not part of Python itself.

**Your own tests.** Write tests of your own in `work/tests/`, and a command `work/run-tests` that runs them all and ends with exit code 0 only when all pass. In `work/TESTS.md` say what they cover, what they do not, and whether they all pass. They do not count toward acceptance.

**If a part of the intent, or of the standard it points to, cannot be built from**, do not guess in silence. Write a claim in `work/CLAIMS.md`: the part, why you cannot build from it, and what you assumed so that you could go on.

**When you are done**, write `work/HANDOVER.md`: for each requirement C1 to C20, what your work does about it; and anything you did not do.
