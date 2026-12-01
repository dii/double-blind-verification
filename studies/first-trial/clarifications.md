---
kind: record
status: all seven closed by the holder of the needs on 2026-11-25
standing: "Clarifications to the trial component's intent: six closed before the trial, and a seventh during it. Under the method each was a claim that a part of the intent could not be built from (R7). The holder of the needs closed all seven on 2026-11-25 (R8), and this page is the record of how they closed (R10). The six are folded into component-intent.md as its third version, and the seventh makes its fourth. Written by the session that operated the trial. The first five gaps were found on 23 November 2026 by the author of the trial's first design."
---

# Six clarifications to the component's intent

1. **Time limits for the three newer commands.** `INFO` is answered within 200 ms, like `GET`. `NUM` and `HELLO` are answered within 5 s, like `SET`.
2. **What counts as a whole number.** An optional minus sign, then digits with no leading zero, or `0` alone. Anything else is not a number.
3. **The 64-byte limit** is on what the device receives. An answer may be longer.
4. **Checksum digits.** The device accepts either case and always sends upper case.
5. **A line that is not in the `$...*hh` form**, an empty line included, is refused with a new refusal, `ERR,FMT`.
6. **The PC build.** One program. It reads commands on standard input and writes answers on standard output. It keeps its settings in the file named as its first argument. Ending the program at any moment stands for a power cut, and starting it again for power returning.

## How they closed

On 25 November 2026 the owner, who holds the component's needs, approved all six. All six are in `component-intent.md`, third version. Who raised them: the first five by the author of the trial's first design, a fresh Claude Opus run, from reading the intent, before any work or check existed; the sixth by the session, when planning how the PC build would be run.

## A seventh, raised during the trial

7. **What a line is.** A line is everything up to the line feed. Junk before the `$` gets `ERR,FMT` and changes nothing.

How it arose. The producer's first handover carried a claim (its claim 4) that the intent could not be built from on this point: C10 refuses a line that is not in the form, C11 says the next well-formed line after any bytes is answered, and the intent did not say whether a good command with junk in front of it, and no line feed between, is a line in the form. The producer assumed that a `$` starts a new line wherever it appears. The agent that built the check, which never saw the work, had read the same words the other way. Of the producer's ten claims and the check builder's fifteen, this was the only point where the two disagreed.

How it closed. The session put both readings to the owner as two options and recommended A. Option A said that a line is everything up to the line feed, and that junk before the `$` gets `ERR,FMT` and changes nothing. Option B said that a `$` starts a new line wherever it appears, and that what came before it is dropped with no answer. On 25 November 2026 the owner chose option A. The sentence is in `component-intent.md`, fourth version, in the paragraph that describes the line. It touches C10 and C11 and nothing else.
