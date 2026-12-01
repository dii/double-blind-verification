---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent and one result of the check as its only other inputs. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: write what is sent to the producer

The intent is in `inbox/intent.md`, with the public standard it points to in `inbox/rfc5545.txt`. The result of the check on the producer's work is in `inbox/result.json`: for each requirement (C1 to C20) the verdict of each run and the check's own detail. `inbox/note.md`, if it is there, holds rulings by the holder of the needs that you must follow.

Write one file, `sent.md`, for the producer. It has three parts.

**Refused.** For each requirement whose verdict is `refuse`: its number and title, then in the words of the intent what the work did that the requirement does not allow, and what the intent asks for instead. Describe the kind of input and the kind of answer. Rules:

- Never give the exact bytes the check sent, how many cases it tried, in what order, its timings, or anything else about how it works. "A line holding deeply nested JSON" is right; the line itself is not.
- Never say what to change in the code.
- If the detail shows several different faults under one requirement, state each, shortly.
- If the two runs did not agree on a requirement, say only that the check gave no steady verdict on it and that it is being looked at.

**Not judged.** One line for each requirement with `not_checked`: that it was not judged on the PC build, and why, in a few words.

**The rest.** One sentence: the requirements not named above were not refused in this run, and that is not yet a pass, because a pass counts only once the check has been shown to refuse faulty work.

Keep it short: a producer should read it in two minutes.
