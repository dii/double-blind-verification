---
kind: record
status: current
standing: "The brief for the seat that writes the intent of the stlink-mcp study's first cut. Given to that seat with the public material of the starting point and the questions file. Binding on that seat."
---

# Your task: write the intent for part of a tool server

`inbox/` holds the public material of a tool server as it stood on one day:

- `README.md`: what the server is for and how it is used.
- `NEEDS.md`: the needs its tests are for, each with a short label such as X1 or LP4.
- `AGENTS-intent.md`: nine needs that apply across the whole server, N1 to N9.
- `tools.json`: every tool as the server itself reports it to a client: name, description, parameters and the form of its result.
- `contract.md`: the written contract for decoding the fault registers.
- `recorded/`: output that the vendor's command-line tools really printed, kept by the project. The file names say what each one is.
- `install-layout.txt`: the names of the files and folders in a real install of the vendor's tools.
- `intent-questions.md`: questions you answer before you write.

The server lets an AI agent work on a microcontroller board through the vendor's command-line tools. A client talks to it over the Model Context Protocol on standard input and output.

## The part to write the intent for

Write the intent for this part only:

- the four tools `list_probes`, `board_state`, `read_memory` and `read_fault_status`;
- what any tool does with its arguments and its files before it touches a probe;
- what the server does with its settings when it starts.

Put a need into the intent only if a pass or a fail on it can be decided in this way: by calling the server over its protocol, reading what it answers, and looking at how stand-in copies of the vendor's tools were called, where a stand-in only prints recorded output and writes down its arguments. A need that can only be decided with the vendor's debugger, its debug server, a serial console or a real board is out of this part: list it under what is not covered, with its label.

## What to do

1. Answer every question in `intent-questions.md`, in a file `ANSWERS.md`. For each, give the answer and the place in the material it comes from, or write "not settled by the material".
2. Write `intent.md` with these sections:
   - `## What it is`: a few sentences.
   - `## Needs`: the needs this part serves, in the words of the material, each with its label from the material.
   - `## Not covered`: the needs and tools that are out of this part, by label, and anything the part deliberately does not do.
   - `## The interface`: everything a builder of a check needs and that the material states. How a client reaches the server. Each tool in scope with its parameters and what its result contains. The settings. How the server finds the vendor's tools, and what a check must put in place for the server to find stand-ins. What is known from the material about how the vendor's tools are called and what they print, pointing at files in `recorded/` by name. How someone watching only the stand-in tools can tell that the probe was touched or the target reset, as far as the material says.
   - `## Requirements`: each as `**T1 Short title.** One or two sentences a reader can decide pass or fail against. *(labels of the needs it serves)*`, numbered T1 upward. Aim for 15 to 25. Each requirement is about one thing. Between them they cover every need in the Needs section.
3. Write `QUESTIONS.md`: every point that a builder of a check would have to guess and that the material does not settle. For each: the point in one sentence, the readings you can see, the reading you suggest and why in one sentence. Number them. These go to the person who holds the needs. Do not settle them yourself in `intent.md`: where a requirement depends on an open point, write the requirement for the reading you suggest and mark it `(depends on question N)`.

Do not copy long passages from the material. Do not describe how the server is built inside. Do not invent behaviour the material does not state.

Your final message: the number of requirements, the number of open questions, and anything in the material that looked wrong or contradicted something else.
