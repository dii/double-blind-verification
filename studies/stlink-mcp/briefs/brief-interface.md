---
kind: record
status: current
standing: "The brief for the seat that writes the interface reference in the stlink-mcp study's first cut: names and forms taken from the source code as of the starting point, for points the public material does not give. Binding on that seat."
---

# Your task: write down names and forms, and nothing else

`inbox/work/src/` is the source code of a tool server. `inbox/intent.md` is a draft intent for part of it, written by someone who has never seen the code. `inbox/points.md` lists points about names and forms that the public material did not give and that a builder of a check needs.

Write `interface-reference.md`, with one numbered section for each point in `inbox/points.md`, answering it from the code:

- for a result: the names of its fields, their nesting and the form of their values, for a call that succeeds;
- for the vendor's programmer: the exact arguments the server passes for each kind of request it makes in the four tools `list_probes`, `board_state`, `read_memory` and `read_fault_status`, in the order it makes them when everything answers normally, and which argument tokens mean a reset, a halt, a connect under reset, an access port, JTAG, shared mode;
- for the vendor's output: which lines the server reads from it and in what form it expects them, including a read of more than one word;
- for the install: which files and folders must exist for the server to use it, and where it looks for register description files and how it picks one;
- for constants: address bounds, built-in lists, bit positions, names of known cores, limits.

Rules:

- Describe what is in the code. Do not say what should be.
- Do not describe what the server does with a bad or unknown argument, a missing or malformed file, a bad setting, an install that is incomplete, or a vendor tool that fails, times out or prints something unexpected. Where a point asks for that, write "not answered here".
- Do not quote code. Give names, argument tokens, line forms and numbers.
- Keep to the four tools named above and to start-up.
- Do not start the server and do not run any of the vendor's tools.

Your final message: the points you answered, the points you left as "not answered here", and anything in the draft intent's interface section that the code contradicts, as a list of plain differences in names or forms only.
