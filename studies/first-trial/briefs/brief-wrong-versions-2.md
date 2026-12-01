---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent (fourth version) as its only other input. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: a second set of wrong versions

`inbox/component-intent.md` is now the fourth version of the intent: one sentence was added, in the paragraph that describes the line, saying that a line is everything received up to the line feed, so a line with anything before its `$` is not in the form. Read all of it again.

`wrong/INDEX.md` lists the wrong versions you made before. Leave `wrong/` as it is. You may reuse its sources as a starting point, once you have made them follow the new sentence.

**Make twelve new wrong versions in `wrong2/`**: three for each of C1, C4, C5 and C11. Each must be different in kind from every fault in `wrong/INDEX.md` under the same requirement. The same bug at another boundary, or on another command, is not different in kind.

The rules are the ones you had before:

- Each is a folder `wrong2/<short-name>/` with its source and a `Makefile`, so that `make pc`, run inside the folder, produces `build/pc/settings-store`, behaving as the intent's paragraph "The PC build" says except for its one fault. C with `gcc` and `make` only, the C standard library and POSIX, no warnings under `-Wall -Wextra`.
- `FAULT.md` in each: in the words of the intent, the requirement the version breaks and exactly what the fault makes the program do. One short paragraph.
- A fault that is easy to miss is worth more than one that breaks everything. Apart from its one fault, a version is as right as you can make it: try each one yourself and make sure nothing else in it is wrong.

**Also write `wrong2/INDEX.md`**, one line for each version in this form, with nothing else on the line:

`- \`name\` — C5 — what the fault makes the program do, in a few words`

You will not see the real work or the check that these are used on.
