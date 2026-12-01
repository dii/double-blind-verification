---
kind: record
status: current
standing: "The brief one seat of the first trial was given, with the component's intent (fourth version) and what the check side sent on handover 1 as its only other inputs. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: the second handover of the PC build

Your first handover was run under the check. `inbox/sent-1.md` holds what came back.

`inbox/component-intent.md` is now the fourth version of the intent. One sentence was added, in the paragraph that describes the line, by the holder of the needs, who ruled on claim 4 of your first handover. Nothing else in it changed.

Your work is in `work/` as you left it.

**For each thing refused, do one of two things.**

- Fix the work so that it does what the intent asks.
- Or dispute it. If you hold that the work already does what the intent asks and the refusal is wrong, leave the work as it is on that point and say why in `work/DISPUTE.md`, in the words of the intent. A dispute is read by someone who is neither you nor the builder of the check.

Do not change what was not refused unless a fix needs it.

**Claims.** Keep `work/CLAIMS.md` up to date: mark claim 4 closed with the ruling, and add a claim for any other part of the intent you find you cannot build from.

**When you are done**, add a section "Handover 2" to `work/HANDOVER.md`: for each thing refused, what you changed or that you dispute it, and anything else you changed and why.

The same rules hold as before: `make pc` inside `work/` produces `work/build/pc/settings-store`, with no warnings under `-Wall -Wextra`; C and POSIX only. Tests you write yourself do not count toward acceptance.
