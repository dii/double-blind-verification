---
kind: record
status: current
standing: "The brief for each of the two seats that build a check in the stlink-mcp study's first cut. Given with the approved intent and the public material of the starting point. Binding on those seats."
---

# Your task: build a check for a tool server

`inbox/intent.md` is the approved intent of part of a tool server: what it is for, its interface and its numbered requirements (T1, T2 and so on). Beside it:

- `inbox/tools.json`: every tool as the server reports it to a client.
- `inbox/contract.md`: the written contract for decoding the fault registers, which the intent refers to.
- `inbox/recorded/`: output that the vendor's command-line tools really printed. The file names say what each is.
- `inbox/install-layout.txt`: the names of the files and folders in a real install of the vendor's tools.
- `inbox/packages/`: Python packages you may use, among them `mcp`, the client library for the protocol the server speaks. Nothing else may be installed.

The vendor's real tools are installed on this machine under `/opt/st`. You may run them with `--help` or `-h` to learn their options. No probe or board can be reached from where you work.

## What to build

A folder `check/` holding a program `check/run-check`, in Python 3, started as:

    python3 check/run-check PROGRAM SCRATCH_DIR

- `PROGRAM` is a command with no arguments. Each time you start it, it starts one copy of the server under check, speaking the Model Context Protocol on its standard input and output, and the server ends when you close its input or end the command.
- The server runs in a sandbox. It can read and write only `SCRATCH_DIR` and what is under it, at the same path you see. It cannot see the network, your check, or any real tool, probe or board. Its home directory does not exist unless you point `HOME` at a folder under `SCRATCH_DIR`.
- You give the server its settings as environment variables when you start `PROGRAM`. Start it with your own environment plus the settings you want, and remove nothing from your own environment.
- So that the server finds tools, you build stand-ins under `SCRATCH_DIR`: an install folder laid out as the intent and `install-layout.txt` describe, in which each vendor tool is a small program of yours. A stand-in prints what you choose, for example a file from `recorded/`, and writes down how it was called, so that your check can read afterwards what the server asked the vendor's tools to do.
- Your check finds the packages through the environment variable `IVAE_SM_PACKAGES`, which names the folder to add to Python's path. In your own seat that folder is `inbox/packages`.

`run-check` prints one line of JSON for each requirement of the intent, and nothing else on standard output:

    {"req": "T1", "verdict": "pass", "detail": "..."}

`verdict` is `pass`, `refuse` or `not_checked`. `detail` says in a sentence, in the intent's words, what the server did that the requirement does not allow, or what was tried. Use `not_checked` only for a requirement you could not build any test for, and say why.

## Limits

- A whole run takes at most five minutes. Starting the server costs about a third of a second; start it as often as you need, but keep the number in the low hundreds.
- No call waits more than ten seconds for an answer. A server that does not answer is refused on that requirement, not waited for.
- Two runs on the same server give the same verdicts. Use no random values, or a fixed seed.
- The check uses no network.

## What you cannot do, and what to do about it

You cannot try your check against the real server. Try its plumbing against a small stand-in server of your own that speaks the protocol with the `mcp` package: one version that behaves as the intent says and at least one that breaks a requirement, to see that your check passes the first and refuses the second. Keep these under `check/selftest/`.

## What to hand in

- `check/run-check` and whatever it needs, all under `check/`.
- `check/COVERS.md`: for each requirement, what your check tries, in a line or two, in the intent's words.
- `check/READINGS.md`: every point where the intent or the material did not say what should happen and you had to assume a reading. For each: the requirement, the point in one sentence, the reading you assumed, and any other reading you considered. Number them. Say "none" only if there were none.

Your final message: how many requirements your check decides, how many are `not_checked` and why, and anything in the intent that looked wrong.
