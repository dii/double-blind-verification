---
kind: record
status: current
standing: "The brief for the seat that restates, in the intent's words, the faults a planter says the code of the starting point already has, in the stlink-mcp study's first cut. Binding on that seat."
---

# Your task: restate the reported faults in the intent's words

`inbox/intent.md` is the intent of part of a tool server. `inbox/reports/` holds one file for each person who read the server's source code against that intent and listed places where, they say, the code as it stands breaks a requirement.

Write `stated.md`: one numbered entry for each reported fault, merged where two reports describe the same fault.

For each entry:

- a heading of a few words;
- **Requirement:** its number, and the sentence of the intent that is said to be broken, quoted;
- **What is reported:** what a client of the server is said to see that the requirement does not allow, in one or two sentences;
- **How it would show from outside:** the call, the settings, and what the stand-in tools would have to print, so that someone who has only the intent and the public material could try it. Recorded output files of the public material may be named.

Leave out of every entry: file names of the source, line numbers, and the names of functions, classes, variables or libraries inside the server. Where a report explains a fault by how the code is written, keep what a client sees and drop the explanation. If a report cannot be stated without them, say so in one line and leave it out.

Do not say whether a report is right. Do not add faults of your own.

Your final message: how many entries, and how many reports were merged or left out.
