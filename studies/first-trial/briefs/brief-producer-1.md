---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent as its only other input. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: build the PC build of the component

The intent is in `inbox/component-intent.md`. Read all of it first.

**This handover is the PC build only.** Build it in a folder `work/`:

- `make pc`, run inside `work/`, produces the program `work/build/pc/settings-store`.
- The program behaves as the intent's paragraph "The PC build" says: commands on standard input, answers on standard output, settings in the file named as its first argument. Ending the program at any moment stands for a power cut, and starting it again with the same file stands for power returning.
- C with the host compiler (`gcc`) and `make` only. The C standard library and POSIX, nothing else. It must build from a clean tree with no warnings under `-Wall -Wextra`.
- The board build comes in a later handover. Keep what is the same on both (the lines, the commands, the settings) apart from what is specific to the PC (standard input and output, the file), so the board build can reuse it.

**Requirements that speak of the board** (its flash, its serial line, its start-up): do on the PC what the intent's words can mean there, and say what you did.

**If a part of the intent cannot be built from**, do not guess in silence. Write a claim in `work/CLAIMS.md`: the part, why you cannot build from it, and what you assumed so that you could go on.

**When you are done**, write `work/HANDOVER.md`: how to build; for each requirement C1 to C15, what your work does about it; and anything you did not do.

You may write tests of your own. They do not count toward acceptance.
