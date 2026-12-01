---
kind: record
status: current; edited for publication on 29 November 2026
standing: "What the first trial of the method runs on, and under what authority. Written by the session that operated the trial. Binding on any session that runs a step of the trial. The basis named here is fixed for the trial: a later change to any of these files does not change what the trial ran on."
---

# The first trial: what it runs on

**Names.** On 30 November 2026 some of the method's words were renamed, after this study ran. The briefs, the result files and the scripts are records of what ran and keep the earlier words: wrong version (now faulty implementation), planted copy (faulty copy), planter (maker of faulty copies), maker of wrong versions (maker of faulty implementations), untold fault (undisclosed fault), starting point or base (original), countable (eligible), shown strength (strength), real catch (real fault detection), assumed reading (assumed meaning), kept check (existing check) and hand (party). The roles were renamed the same day, and the records keep their earlier names too: holder of the needs (now intent owner), person who answers for a release (release approver), party that rules on disputes (arbiter), party that checks the intent (requirements reviewer), party that takes the sample (spot-checker), checker of the record (record auditor) and whoever sets the parties to work and moves files (blind relay). In this study "runner" is the program that ran the checks, and it keeps that name. In this study a builder's "claim" also carried the meaning it had assumed; the method now records that as an assumed meaning, and keeps "claim" for a record saying that some part of the intent cannot be built.

On 25 November 2026 the owner chose to run the first trial of the method (then called Independent Verification) now, on the documents as they stood, without first reviewing them. He said that when he reviews them he always finds something to question, so the trial should go ahead.

So the trial runs on documents he has not reviewed in this form. None of them is approved by this, and nothing was written into `docs/method/` because of it. What the trial shows goes back to him with the documents.

## The basis, fixed at commit `d31e7d4` of the working repository

| What | File | sha256, first 16 |
| --- | --- | --- |
| The method's background page | `docs/method/README.md` | `cc4b1aab4d5b20ee` |
| The definitions | `docs/definitions.md` | `016524cd47e534f1` |
| The needs | `docs/method/needs.md` | `1074040c5524b62f` |
| The non-goals | `docs/method/non-goals.md` | `c191d22213a1c94e` |
| The requirements he read on 23 November | `docs/method/requirements.md` | `7b856916248b786a` |
| Corrections to the requirements, drafted and not reviewed by him | The corrections to the requirements, drafted by a fresh Claude Opus run; a file of the working repository; not published | `ba5294bab295ab8d` |
| The design, fourth version, not reviewed by him | The fourth version of the design, drafted by its author, a fresh Claude Opus run; a file of the working repository; not published | `0df9f6df172bd7c2` |
| The component's intent, third version, approved by him on 23 and 25 November: what the first four seats were given | `studies/first-trial/component-intent.md` at commit `5433986` of the working repository | `bff69f0bf1b64c6c` |
| The component's intent, fourth version, with his ruling of 25 November on what a line is: what every later seat is given | `studies/first-trial/component-intent.md` | `4ebc598c7c7c4f46` |

The hashes are of the files as they stood in the working repository, which is not published, on 25 November 2026; the method's documents published in this repository are later versions, and the component's intent is published with an edited header and an unchanged body.

Of the corrections, the trial uses the twelve that the session sorted as the ones the design rests on: R11, R12, R16, R18, R41, R42, R43, R44, R46, R48, R49 and R58. The other ten are not used.

## One departure from the design as written

View 3, point 11 of the fourth version says any faulty copy the check misses stops the pass. Its author noted that it had read the session's direction more strictly than was meant. The trial uses the narrower rule both independent readers asked for: the pass on a requirement stops only when the fault stated is one the handed-over work already has, so that the copy is the same as the original. A planted fault the check misses counts against the rate, and the check's builder is told.

## The component's intent

The owner approved its second draft on 23 November. On 25 November he approved all six clarifications recorded in `clarifications.md`. The third version, with them folded in, is what the first four seats were given (the producer, the check builder, the maker of faulty implementations and the maker of faulty copies). Its hash in the table above was taken after that change; the rest of the basis is as fixed above.

A seventh clarification came out of the trial itself on 25 November. At its first handover the producer claimed that the intent did not say whether a good command with junk in front of it is a line in the form, and the check's builder had read it the other way. The owner was shown two readings as options A and B. He chose option A, which says that a line is everything up to the line feed, and that junk before the `$` gets `ERR,FMT`. That sentence makes the fourth version. It touches C10 and C11. Anything that rested on those two before the ruling is read again against the new sentence before it is relied on, and the trial's record says how each item came out.

## What this replaces

This trial replaces an earlier comparison: a drafted pre-registration, never signed and never run, of whether a hidden check adds to a visible reviewer on firmware at the bench. It is not published. On 22 November 2026 the owner asked whether it tried to make something quantitative out of a question that by its nature has too many variables to give a reliable conclusion. It was set aside for a trial that runs the method once and reports what happened.
