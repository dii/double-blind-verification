---
kind: record
status: current
standing: "The brief for the fresh reader of step 6 of the stlink-mcp study's first cut, who maps each later-fixed defect to the intent before any check is run on the code. Binding on that seat."
---

# Your task: map each defect to the intent

`inbox/intent.md` is the approved intent of part of a tool server. `inbox/NEEDS.md` is the list of needs as the project had written it on the day the intent is taken from. `inbox/defects.md` lists defects that were found in the server and fixed after that day, each as its fix described it.

For each defect in `inbox/defects.md`, write one section in `mapping.md`, under the defect's number:

- **In scope:** yes, no, or cannot tell. A defect is in scope if the wrong behaviour could be seen through the part of the server the intent covers: by calling one of the tools the intent covers or starting the server with some setting, and reading what comes back and how stand-in copies of the vendor's tools were called. Say in one sentence why.
- **Requirement broken:** the number of the requirement of `inbox/intent.md` that the wrong behaviour breaks, or "none". If more than one, give the one that fits best first. Quote the words of the requirement that the behaviour breaks.
- **Need written that day:** the label of the need in `inbox/NEEDS.md` that already asked for the right behaviour, with its words, or "none".
- **How sure:** sure, likely, or cannot tell.

Then a table at the end: one row for each defect, with the four answers.

Judge the intent as it is written. Do not say what a check would or would not catch.

Your final message: how many defects are in scope, how many break a requirement, and how many had their need written that day.
