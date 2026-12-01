---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the intent's second version as its only new input. Its maker has not been told, and is never told, what any check missed. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: a third set of wrong versions

`inbox/intent.md` is the intent's second version, as in your last round. Your earlier wrong versions are in `wrong/` and `wrong2/`, and your base that follows the second version is in `base2/`. Leave them all as they are.

**Make forty new wrong versions in `wrong3/`**: two for each requirement C1 to C20. Each is a full copy of `base2/` with one fault put in on purpose, so that `wrong3/<short-name>/occur` runs, with a `FAULT.md` as before: in the words of the intent, the one requirement the fault breaks and exactly what it makes the program answer, with one request that shows it.

- Each must be different in kind from every fault under the same requirement in `wrong/INDEX.md` and `wrong2/INDEX.md`. The same bug at another boundary, or on another rule part, is not different in kind.
- A fault that is easy to miss is worth more than one that breaks everything. One fault in each version; apart from it, the version answers as `base2/` does. Try each one.

**Also write `wrong3/INDEX.md`**, one line for each version in the same form as before:

`- \`short-name\` — C5 — what the fault makes the program answer, in a few words`
