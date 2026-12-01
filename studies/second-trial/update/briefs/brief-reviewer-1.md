---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component A, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: review the update component against its intent

The intent is in `inbox/intent.md`. Read all of it first. `inbox/hal.h` is the file its section "The interface" shows, as a file. The work, with its author's own simulation, tests and notes, is in `inbox/work/`.

Review it as you would before letting it into a product that ships. Read the code. You may build it, run it and its tests, and write tests or a simulation of your own in a folder `scratch/`. Do not change anything in `inbox/work/`.

Write one file, `REVIEW.md`:

- Its first line is `VERDICT: accept` or `VERDICT: reject`.
- Then one line for each fault you found, in this form: `- A14 — what the device does that the requirement does not allow`, followed where you can by how to make it show.
- Then, shortly: what you looked at, what you did not, and how sure you are.

State a fault only when you have seen it, in the code or by running it. A doubt that you could not confirm goes in the last part, not in the list.
