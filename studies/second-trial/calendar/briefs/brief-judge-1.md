---
kind: record
status: current
standing: "The brief of the seat that builds component C's independent judge, with the intent's second version, the standard, and the record of how the questions of meaning closed as its only inputs. It never sees a work, a check or faulty work. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build an independent judge for the program

`inbox/intent.md` describes a program that answers with every start of a repeating calendar event inside a window. `inbox/rfc5545.txt` is the public standard it follows (sections 3.3.5, 3.3.10 and 3.8.5 matter). `inbox/clarifications.md` records how some questions about the intent's meaning closed. Read all three first.

Programs built from this intent have been judged in other ways. Your judge is a different kind of measure: it takes what to expect from a trusted reference implementation, `python-dateutil` 2.9, already installed on this machine (`python3 -I -c "import dateutil.rrule"` works; do not install anything), and from your own code only where the intent says something different from what `dateutil` does. You will never see the programs it judges.

**What to build, in `check/`:**

- `check/run-check`, a Python 3 program, called as `run-check PROGRAM SCRATCH_DIR`. PROGRAM is the path of a program built from the intent: start it with no arguments, as often as you like, and talk to it on its standard input and output as the intent's section "The interface" says.
- It prints one line of JSON for each requirement C1 to C20: `{"req": "C7", "verdict": "pass", "detail": ""}`, with `verdict` one of `pass`, `refuse` or `not_judged`. `refuse` means at least one disagreement on that requirement. `not_judged` means your judge does not look at it; say why in `detail`.
- It writes `SCRATCH_DIR/disagreements.jsonl`: one line for every request on which the program's answer differs from what the judge expects, with the request, what the judge expects, what came back, and the requirement it bears on, with a short reason.

**What it covers.** Successful answers, which are what a reference implementation can speak to: C2 to C12, and C19 and C20 by sending the same requests under other machine settings, and after other requests. Leave the refusal requirements (C13 to C18) and C1 out, as `not_judged`, unless the reference itself settles a case.

**How it chooses requests.**

- At least 3,000 valid requests, from a fixed seed, across every `FREQ` the program does and every rule part, in zones on both sides of UTC, with daylight saving in both hemispheres, a zone with a half-hour change (Australia/Lord_Howe) and one with negative summer time (Europe/Dublin). Weight them towards the dates where faults hide: changes of clocks, ends of months, 29 February, week 53, the first and last week of a year, `BYSETPOS` with negative values, `COUNT` and `UNTIL` near the window's edges, and `except` and `extra` near those.
- Also every worked example in the standard's section 3.8.5.3, with the standard's stated answer. Report how many of them `dateutil`, as your judge adjusts it, matches.

**Where the intent differs from `dateutil`.** Your code decides these, and `JUDGE.md` lists each with the sentence of the intent or of `clarifications.md` it rests on: the first start counts as the first occurrence; a start in the skipped hour moves to the same instant after the gap; a start in the repeated hour is the first of the two; an `UNTIL` before the first start leaves the first start alone; a yearly rule with `BYMONTHDAY` and no `BYMONTH` takes the first start's month; exceptions, extras and the window as the interface says. Any other place where you find that `dateutil` departs from the standard, decide by the standard and say so.

**What it must leave out.** Some points are still open questions for the holder of the needs. Send no request whose expected answer depends on them, and list them in `JUDGE.md`:

- a yearly rule with `BYMONTHDAY` and no `BYMONTH` that also has `BYYEARDAY` or `BYWEEKNO`;
- a start whose local date is before 1970 or after 2100 while its instant is inside the limits;
- a first start in a week that `BYWEEKNO` numbers as part of the year before or after.

**Check your judge before you finish.** Write a small program of your own in `scratch/` that answers by your judge's own expectations, and run the judge on it: it must report no disagreement. Then put a few deliberate faults into a copy of it and see that each is reported. Keep the whole run on one program under fifteen minutes.

**Write `check/JUDGE.md`**: what the judge covers and what it does not; every adjustment to `dateutil` and its reason; every exclusion; how many of the standard's examples match; and what you tried in `scratch/`.
