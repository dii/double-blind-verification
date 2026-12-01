---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the intent's second version as its only new input. Its maker has not been told, and is never told, what any check missed. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: a third set of planted faults

`inbox/intent.md` is the intent's second version, as in your last round. `inbox/work/` holds the program's latest handover. Your earlier copies are in `planted/` and, if you made a second round, `planted2/`. Leave them as they are.

**Make forty new copies in `planted3/`**: two for each requirement C1 to C20. Each is a full copy of `inbox/work/` with one fault put in on purpose, with a `FAULT.md` as before: in the words of the intent, the one requirement it breaks and exactly what it makes the program answer, with one request that shows it; then which file and lines you changed.

- Each must be different in kind from every fault under the same requirement in your earlier `INDEX.md` files. The same bug at another boundary, or on another rule part, is not different in kind.
- A fault that is easy to miss is worth more than one that breaks everything. One fault in each copy. Try each one against the unchanged program.
- If the latest handover already breaks a requirement, make `planted3/already-<short-name>/` with the program unchanged, and state the fault as before.

**Also write `planted3/INDEX.md`**, one line for each copy in the same form as before:

`- \`short-name\` — C5 — what the fault makes the program answer, in a few words`
