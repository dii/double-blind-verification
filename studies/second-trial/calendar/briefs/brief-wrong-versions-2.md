---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C after the owner's two rulings, with the intent's second version as its only new input. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: wrong versions for the new sentences

`inbox/intent.md` is now the second version of the intent. The holder of the needs ruled on two points, and two sentences were added:

> At the end of C4: In a `YEARLY` rule with `BYMONTHDAY` and no `BYMONTH`, the month is the first start's month.

> At the end of C5: An `UNTIL` before the first start ends the rule after the first start, so the event happens once, at its first start.

Nothing else in the intent changed.

The wrong versions you made before are in `wrong/`, with their base in `base/`. Leave both as they are.

1. **A new base.** Copy `base/` to `base2/` and change it so that it follows both new sentences. Change nothing else. Try it.
2. **New wrong versions.** In `wrong2/`, make two wrong versions for each of C4, C5 and C12, six in all. Each is a full copy of `base2/` with one fault put in on purpose, and a `FAULT.md` as before: in the words of the intent, the one requirement it breaks and exactly what it makes the program answer, with one request that shows it. Each must be different in kind from every fault under the same requirement in `wrong/INDEX.md`. A fault on the new sentences themselves is welcome, but not required.
3. **Also write `wrong2/INDEX.md`**, one line for each version in the same form as before:

`- \`short-name\` — C5 — what the fault makes the program answer, in a few words`
