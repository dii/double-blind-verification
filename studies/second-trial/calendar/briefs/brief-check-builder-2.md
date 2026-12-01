---
kind: record
status: current
standing: "The brief a check builder seat of component C is given for the second trial's one round of improvement (rule 4), with the intent's second version and a list, in the intent's words, of the stated faults its check did not refuse as its only new inputs. The list is in the trial's record and not in this repository. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: the second version of the check

Your check is in `check/` as you left it, with `COVERS.md`, `CLAIMS.md` and `CHANGES.md`. It has been run on faulty versions of the program made by hands who never saw it. `inbox/missed-1.md` says, in the intent's words, which of their stated faults it did not refuse. Read it first. `inbox/intent.md` is the intent as you last had it.

You are still given no work, and none of the faulty versions.

**What to change.**

- For each item of `missed-1.md`, ask what kind of case your check lacked, and add that kind. Do not add one case that fits one line of the list: the next version is judged on faulty versions made after this one, by hands that do not know what was missed.
- Weaken nothing. Whatever the present version refuses, the new one must refuse.
- Everything else in your first brief still holds: `check/run-check PROGRAM SCRATCH_DIR`, Python 3 with the standard library only, one line of JSON for each requirement C1 to C20, `not_checked` only for what running the program cannot show, the same verdicts every time, every wait with a time limit, the whole run on one program within ten minutes.

**Write `check/CHANGES-2.md`**: for each item of `missed-1.md`, what kind of case was missing and what you added; then anything else you changed, and why. Bring `COVERS.md` and `CLAIMS.md` up to date.

You may write throwaway programs of your own to try the check on, in `scratch/`. They are not part of the check.
