---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C after the owner's two rulings, with the intent's second version as its only new input. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: planted faults for the new sentences

`inbox/intent.md` is now the second version of the intent. The holder of the needs ruled on two points, and two sentences were added:

> At the end of C4: In a `YEARLY` rule with `BYMONTHDAY` and no `BYMONTH`, the month is the first start's month.

> At the end of C5: An `UNTIL` before the first start ends the rule after the first start, so the event happens once, at its first start.

Nothing else in the intent changed.

`inbox/work/` holds the program's latest handover, which its author changed to follow both sentences. The copies you planted before are in `planted/`; leave them as they are.

1. In `planted2/`, make two copies for each of C4, C5 and C12, six in all. Each is a full copy of `inbox/work/` with one fault put in on purpose, with a `FAULT.md` as before: in the words of the intent, the one requirement it breaks and exactly what it makes the program answer, with one request that shows it; then which file and lines you changed. Each must be different in kind from every fault under the same requirement in `planted/INDEX.md`. Try each one against the unchanged program.
2. If the latest handover already breaks a requirement, make `planted2/already-<short-name>/` with the program unchanged, and state the fault as before.
3. **Also write `planted2/INDEX.md`**, one line for each copy in the same form as before:

`- \`short-name\` — C5 — what the fault makes the program answer, in a few words`
