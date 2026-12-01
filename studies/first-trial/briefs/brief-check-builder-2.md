---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent (fourth version) and a list, in the intent's words, of the stated faults its check did not refuse as its only other inputs. The list is in the trial's record and not in this repository. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: the second version of the check

Your check is in `check/` as you left it, with `COVERS.md` and `CLAIMS.md`. It has been run on faulty builds made by two hands who never saw it. `inbox/missed-1.md` says, in the intent's words, which of their stated faults it did not refuse. Read it first.

`inbox/component-intent.md` is now the fourth version of the intent. One sentence was added, in the paragraph that describes the line, by the holder of the needs: a line is everything received up to the line feed, so a line with anything before its `$` is not in the form. Nothing else changed. Read your C10 and C11 cases against that sentence and say in `CHANGES.md` whether any of them rested on another reading.

You are still given no work, and none of the faulty builds.

**What to change.**

- For each item of `missed-1.md`, ask what kind of case your check lacked, and add that kind. Do not add one case that fits one line of the list: the same faulty builds will not be what the next version is judged on.
- `not_checked` is only for a requirement that a PC build cannot show at all. For every requirement you judged in the first version, the verdict is now `pass` or `refuse`. When the program does not answer in the time the intent gives, or stops answering, that is a refusal under the requirement you were checking, and `detail` says what was sent and how long you waited. If time runs short, stop a requirement after its first refusals rather than skip it.
- Weaken nothing. Whatever the first version refused, the second must refuse.
- Everything else in your first brief still holds: `check/run-check PROGRAM SCRATCH_DIR`, Python 3 with the standard library only, one line of JSON for each requirement C1 to C15, the same verdicts every time, every wait with a time limit. The whole run on one program may now take up to ten minutes, and a program that answers correctly but slowly must still get a verdict on every requirement.

**Write `check/CHANGES.md`**: for each item of `missed-1.md`, what kind of case was missing and what you added; then anything else you changed, and why. Bring `COVERS.md` and `CLAIMS.md` up to date.

You may write throwaway programs of your own to try the check on, in `scratch/`. They are not part of the check.
