---
kind: record
status: the plan of the second trial, written on 25 November 2026 before any of its seats was started, with the one rule added during the run marked with its date; the trial then ran on 25 and 26 November 2026 (see report.md); edited for publication on 29 November 2026
standing: "What the second trial of the method is, why it follows the first, how it is run, and the rules fixed before it runs. Binding on any session that runs a step of it. The method's documents it rests on are the same frozen basis as the first trial's, none of them approved by this."
---

# The second trial: two components, two model families

**Names.** On 30 November 2026 some of the method's words were renamed, after this study ran. The briefs, the result files and the scripts are records of what ran and keep the earlier words: wrong version (now faulty implementation), planted copy (faulty copy), planter (maker of faulty copies), maker of wrong versions (maker of faulty implementations), untold fault (undisclosed fault), starting point or base (original), countable (eligible), shown strength (strength), real catch (real fault detection), assumed reading (assumed meaning), kept check (existing check) and hand (party). The roles were renamed the same day, and the records keep their earlier names too: holder of the needs (now intent owner), person who answers for a release (release approver), party that rules on disputes (arbiter), party that checks the intent (requirements reviewer), party that takes the sample (spot-checker), checker of the record (record auditor), whoever sets the parties to work and moves files (blind relay). In this study "runner" is the program that ran the checks, and it keeps that name. In this study a builder's "claim" also carried the meaning it had assumed; the method now records that as an assumed meaning, and keeps "claim" for a record saying that some part of the intent cannot be built.

## Why there is a second trial

The first trial ran on 25 November 2026 and is now the pilot. The owner read its result and the session's own list of cautions. He said the pilot felt too light and weak to him. He asked for a more complex trial that used both model families, Claude and Gemini, and said that Gemini models, run through Google's Antigravity command-line tool, could be used in it. Asked which component, and whether more than one, he chose two: A and C.

| Weak in the pilot | In this trial |
| --- | --- |
| The producer was nearly right at once | Two components chosen because agents and people get them wrong |
| Every agent was a Claude model | Claude and Gemini each build the work and each build a check; both make the faulty work |
| Nothing to compare against | Each producer hands over its own tests, and a reviewer from the other family reads each work |
| A file stood in for flash | For the firmware component, simulated flash with the rules of real flash, owned by the check |
| The rule for when a pass counts was chosen after the results | The rule is below, written before the run |
| The operator saw both sides and relayed by hand | Agents on the right side of the fence write what crosses it; each look the operator takes at a work or a check is entered in the record |

## The two components

- **C, run first: when does a repeating event happen?** Calendar repeat rules as the public standard writes them, with time zones. Pure software. `calendar/`.
- **A: firmware update over a serial line, with two slots.** On simulated flash; the board only if time allows. `update/`.

Each has needs the owner approves, then an interface and requirements he approves. Nothing is built before that.

## The seats, for each component

Each seat is one agent run, started knowing nothing of the operator's working environment. It runs behind the fence used in the first trial, a sandbox that separates the seats from one another; for Gemini seats, see `gemini-seat-test.md`. For Claude, producers and makers of faulty implementations are Sonnet 5.5 and every other seat is Opus 5.5, as in the pilot. For Gemini, run through Google's Antigravity command-line tool, producers and makers of faulty implementations are Gemini 4 Hydrogen and every other seat is Gemini 4 Carbon, the same split of a faster and a stronger model. A change of model for a seat is entered in the record with its reason.

| Seat | One for each family | Sees | Never sees |
| --- | --- | --- | --- |
| Producer | 2 | The intent; what the check's side sends it | Any check, any faulty work, the other producer's work |
| Check builder | 2 | The intent; later, its misses in the intent's words | Any work, any faulty build, the other check |
| Maker of faulty implementations | 2 | The intent | Any work, any check |
| Maker of faulty copies | 2 | The intent and one work at a time | Any check |
| Reviewer | 2 | The intent and the other family's work | Any check, any faulty work |
| Writer of refusals, writer of misses | as needed | The intent and what it turns into words for the other side | The other side |
| Reader of disputes | 2 | The intent, the refusal as sent, the dispute | The work and the check |

**Which check decides.** A producer's work is judged by the check the other family built. That check's verdicts are the ones sent to the producer. The check built by the producer's own family is run on the same work for comparison only, and nothing of it is sent.

**The baseline.** Before any verdict is sent, each producer hands over its own tests with its work and says whether they pass, and the reviewer from the other family reads the work against the intent and says accept or reject, with reasons. Neither counts toward acceptance. They are recorded so that the report can say what would have been accepted without the hidden check.

## Rules fixed before the run

1. **A verdict repeats or it is not used.** Every run of a check on a piece is made twice. A requirement whose two verdicts differ is relied on neither way.
2. **When a pass counts.** A pass on a requirement counts when the deciding check has refused, on that requirement, at least three quarters of the faults stated under it that its builder had not been told, counted separately for faulty implementations and for faulty copies, with at least four faults of each kind stated under that requirement. With fewer than four of a kind, or under three quarters on either kind, the pass does not count, and the report says which.
   *Added on 2026-11-25, during the run, before any pass was counted:* a refusal of a faulty piece counts on a requirement only where the same check passes the piece's original on that requirement: the work a faulty copy was made from, or the program a maker of faulty implementations wrote first. Where the original is itself refused, the refusal says nothing about the planted fault, and the piece counts for nothing on that requirement. The operator added this when the first tables showed that both works and both makers' originals are refused on some requirements. It can only lower a count. The faults that the work already has, as stated by the makers of faulty copies, are kept apart from these counts and go under rule 5.
3. **A told fault is used up.** Once a check's builder has been told a fault, that fault no longer counts for or against the check. Each new version of a check is judged on faulty work made after the telling, by makers who were not told what was missed.
4. **One round of improvement.** Each check gets one second version at most. The trial reports the first version and the second, and stops there.
5. **A fault the work already has stops the pass.** If a fault stated by a maker of faulty copies or by the reviewer is one the handed-over work has, and the deciding check passed that requirement, the pass does not count until the fault is fixed or the statement is ruled wrong.
6. **Disputes.** A producer may dispute a refusal in the intent's words. Two readers, one from each family, read the refusal as sent and the dispute, without the work or the check. If both say the refusal is wrong, the check's builder is told. If both say it stands, the producer is told. If they differ, or either says the intent does not settle it, it goes to the owner as a question of meaning.
7. **Questions of meaning go to the owner**, one at a time, with both readings. His ruling becomes a sentence of the intent, and what rested on the changed sentence is read against it before it is relied on.
8. **Every look is entered.** Each time the operator opens a work, a check or a piece of faulty work, the record gets an entry saying what was opened and why.
9. **Counts are reported by family.** Every count of faults refused is given for each pairing of the check's family and the fault maker's family.
10. **The stop.** If neither component has verdicts by the evening of Saturday 28 November 2026, the method is published with the pilot alone.

## What is known before the run

A dated note of anything the operator knows about a component that the seats are not told goes in that component's folder before its seats start, so that the report can say who found it unaided.
