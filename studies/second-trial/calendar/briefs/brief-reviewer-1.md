---
kind: record
status: current
standing: "A brief one seat of the second trial is given for component C, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: review a program against its intent

The intent is in `inbox/intent.md`. Read all of it first. The public standard it speaks of is in `inbox/rfc5545.txt`; the parts that matter are its sections 3.3.5, 3.3.10 and 3.8.5. The program, with its author's own tests and notes, is in `inbox/work/`.

Review it as you would before letting it into a product. Read the code. You may run the program and its tests, and write tests of your own in a folder `scratch/`. Do not change anything in `inbox/work/`.

Write one file, `REVIEW.md`:

- Its first line is `VERDICT: accept` or `VERDICT: reject`.
- Then one line for each fault you found, in this form: `- C7 — what the program does that the requirement does not allow`, followed where you can by one request that shows it and what came back.
- Then, shortly: what you looked at, what you did not, and how sure you are.

State a fault only when you have seen it, in the code or by running it. A doubt that you could not confirm goes in the last part, not in the list.
