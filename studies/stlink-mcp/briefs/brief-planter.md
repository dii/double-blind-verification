---
kind: record
status: current
standing: "The brief for each of the two seats that plant faults in the stlink-mcp study's first cut. Given with the approved intent and the source code as of the starting point. Binding on those seats."
---

# Your task: plant one fault in each of many copies

`inbox/intent.md` is the intent of part of a tool server, with numbered requirements (T1, T2 and so on). `inbox/work/src/` is the server's source code. `inbox/work/README.md` describes it.

Do not start the server and do not run any of the vendor's tools. Work by reading the code.

## Planted copies

For each requirement of the intent, make three copies of `inbox/work/src/`, each with one fault that breaks that requirement and, as far as you can tell, no other.

- Put each copy at `planted/<short-name>/src/`, a whole copy of the source folder with your change in it.
- Beside it write `planted/<short-name>/FAULT.md`: the requirement broken, what a client would now see that the requirement does not allow, and the file and lines you changed.
- The fault must show through the part of the server the intent covers: a client calling one of the tools in scope, or starting the server with some setting, must be able to see the wrong behaviour. A fault that only shows through a tool the intent leaves out does not count.
- The three faults for one requirement should differ in kind, not be three copies of one idea.
- The copy must still start, and must still answer calls.
- Where you cannot find any way to break a requirement that a client could see, make fewer copies for it and say why in the index.

Write `planted/INDEX.md` with one line for each copy, in exactly this form:

    - `short-name` — T7 — what it does wrong, in a few words

Use only letters, digits and hyphens in a short name.

## Faults the code already has

While you read, you will see places where the code as given already breaks a requirement of the intent. Write each one in `ALREADY.md`:

- the requirement;
- what a client would see, and what the requirement asks instead;
- how to see it: which tool is called with which arguments, what is installed and attached at the time, and what comes back;
- the file and lines.

Write only what you are confident a client could see. Write "none found" if you find none.

Your final message: how many copies you made, for how many requirements, and how many faults you listed that the code already has.
