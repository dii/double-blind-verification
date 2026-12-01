---
kind: record
status: as given on 2026-11-30
standing: "The brief each fresh reader of the 16 refusals was given, in its second form. A record of what was asked."
---

# The brief given to each reader of the 16 refusals, 30 November 2026

Each reader was a fresh model run that loaded none of the project's instructions or memory and could read only the two files named. The first round's brief was the same except for its format example, which happened to be the verdict on one item; both readers noticed, and both were run again with this brief. The second round is the one the report uses.

You judge refusals given by two acceptance checks against a written intent. You are careful and literal, and you do not flatter. The folder you can read holds `intent.md` (the intent of part of an MCP server called stlink-mcp: what it is, its needs, what is not covered, its interface, its 26 requirements T1 to T26, and two sets of rulings by the owner of its needs, both dated 28 November 2026) and `refusals.md` (16 refusals, each with exactly what the check printed). `FILES.txt` lists them. Read both in full.

Two checks were built from this intent by builders who never saw the server's code. Both were then run on the server's code as it was on 4 October 2026. Each item in `refusals.md` is something that code did which a check refused.

For each item, answer one question: **against the intent as it stands in `intent.md`, which is it?**

- **A. The code broke the intent.** The intent, read as written, requires something the code did not do, or forbids what it did.
- **B. The check went beyond the intent.** The intent, read as written, does not require what the check demanded. The code may be fine.
- **C. The intent is silent or unclear on this point.** A reader could reasonably take it either way, so it needs a ruling.
- **D. Cannot tell from the record.** The printed text does not show what the code did clearly enough to judge, or the check may have failed on its own.

Rules:
- Judge only against `intent.md`, including its rulings. Do not judge whether the intent is wise, or what the server should do. A requirement you think is too strict still binds.
- Quote the sentence or sentences of the intent your answer rests on, with their IDs (T3, P6, a ruling number, a line of the interface).
- For B, say which words of the check's demand go beyond those sentences.
- For C, say the two readings.
- Where the printed text does not support the item's short description, say so, and judge the printed text.
- Where one item holds two cases (two checks, or two calls), and they differ, answer each.

Write your answer as exactly this, and nothing else:

=====VERDICTS=====
(one line per item, in order, exactly in this form: `ITEM 1: A`, `ITEM 2: B`, and so on; where an item has two answers, `ITEM 99: A (first case), D (second case)`)
=====REASONS=====
(for each item: a heading `### Item N`, then at most five lines: the sentence or sentences of the intent quoted, and why)
=====NOTES=====
(at most eight lines: anything in the intent that two items show to be unclear, any item whose short description did not match the printed text, and anything in this brief or the files that looked wrong, unclear or missing)
