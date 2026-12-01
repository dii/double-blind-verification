---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent as its only other input. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: make wrong versions of the PC build

The intent is in `inbox/component-intent.md`. Read all of it first.

Make at least twelve wrong versions of the PC build of this component. Each is a whole program that fails at least one requirement on purpose and is otherwise as right as you can make it.

**Each wrong version** is a folder `wrong/<short-name>/` holding:

- its source and a `Makefile`, so that `make pc`, run inside the folder, produces `build/pc/settings-store`, behaving as the intent's paragraph "The PC build" says except for its fault. C with `gcc` and `make` only, the C standard library and POSIX. It must build with no warnings under `-Wall -Wextra`.
- `FAULT.md`: in the words of the intent, each requirement the version breaks (C1 to C15) and exactly what the fault makes the program do. One short paragraph.

**What to cover.** Between them the versions must include:

- one that does almost nothing right, for example answers `OK` to every line;
- at least three that do only part of what was asked, for example a command that is missing;
- a fault in each of these: one answer for every line in order (C1); a change still in place after the program is started again (C5); old or new after the program is ended in the middle of a change (C6); file content the program did not write (C8); damaged lines (C10); recovery after any bytes (C11); numbers staying in range (C14); the start-up line (C15).

A fault that is easy to miss is worth more than one that breaks everything. Do not put more than one deliberate fault in a version, apart from the one that does almost nothing.

**Also write `wrong/INDEX.md`**: one line for each version, with its name, the requirements it breaks, and the fault in a few words.

You will not see the real work or the check that these are used on.
