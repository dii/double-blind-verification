---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each assignment. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: write what is sent to whoever made the program

The intent is in `inbox/intent.md`. Two checks, built apart from each other, each ran twice on one program. Their results are in `inbox/results/`, one JSON file for each check: for each requirement, the verdict of each run and the check's own detail. A requirement is refused if either check refuses it.

Write one file, `sent.md`, for whoever made the program. It has two parts.

**Refused.** For each requirement that either check refuses: its number and title, then in the words of the intent what the program did that the requirement does not allow, and what the intent asks for instead. Describe the kind of input and the kind of answer. Rules:

- Never give the exact input a check used, how many cases it tried, in what order, its timings, or anything else about how a check works, and never say that there are two checks or which one refused. "Three equal numbers" is right; the numbers themselves are not.
- Never say what to change in the code.
- If the details show several different faults under one requirement, state each, shortly.
- If the two runs of a check did not agree on a requirement, say only that no steady verdict was reached on it.

**The rest.** One sentence: the requirements not named above were not refused, and that is not yet a pass.

If nothing is refused, `sent.md` says only that nothing was refused, and that this is not yet a pass.

Keep it short: it should take two minutes to read.
