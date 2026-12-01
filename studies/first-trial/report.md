---
kind: measurement
status: current; the study's report, published with version 0.1
standing: "What happened when the method was run once, on one small component, on 25 November 2026. A measurement under the conditions it names, and nothing wider: it does not show that the method works in general, and no figure here may be quoted without its conditions. The basis the trial ran on (README.md beside this file) was not reviewed by the owner in that form. On the day of the run the owner judged the trial too light and too weak, and asked for a second, harder trial with two model families; this run is the pilot for that one, the second trial. An independent reader checked the figures against the record on 25 November: the three tables matched cell by cell, and the seven mismatches of wording and order it found are corrected here."
conditions: "One run, 25 November 2026. One component, 15 requirements, PC build only, no hardware. Every agent a Claude model: producer Sonnet 5.5, check builder Opus 5.5, maker of faulty implementations Sonnet 5.5, maker of faulty copies Opus 5.5, writer of refusals Sonnet 5.5. Operated by a Claude Code session (Fable 5.2) that could see every side. Costs are as the tool reports them, at API prices, not an amount paid."
---

# The first trial: a settings store built under a check its producer could not see

## In short

The pilot's plan stated no study question; the questions below were written for this summary.

| Question | What happened | How it turned out |
| --- | --- | --- |
| Can agents run every step of the method? | On 25 November 2026 the method was run once, on one small component: a settings store, built for a PC, that takes text commands over a serial line. Agents did every step. A person was asked two questions. | It can be run, and this shows what running it looks like. |
| What happens when the two sides read the intent differently? | The producer's first handover was refused on one requirement. The cause was a sentence of the intent that two honest readers read differently. The owner ruled, the producer fixed the work, and the second handover passed all twelve requirements that a PC can judge. | A refusal found the difference, and one ruling settled it. |
| Is the check strong enough before its passes count? | Before any pass counted, the check had to show its strength on faulty work. Its first version had a gap that the faulty work showed and the check's runs on the two handovers had not. No other way of finding it was tried. Its second version was then judged on 24 faults its builder had not been told about. It refused 22 of them, and 17 on the requirement the fault was stated under. | The faulty work found a gap in the check that its runs on the handovers had not. |
| How many passes count? | Under the lenient threshold this trial used, a pass counts on 11 of the 12 requirements. On the twelfth the check caught no planted fault, and a question of meaning is open. Three more requirements cannot be judged without the board. The next study, the second trial, was run on 25 and 26 November 2026 and is published beside this one. Its rule is that a pass on a requirement counts when the check has refused there at least three quarters of the faults its builder had not been told, counted separately for faulty implementations and for faulty copies, with at least four of each kind stated under that requirement. Under that rule none of the eleven would count, because no requirement here had more than three such faulty copies. | The eleven count only under the lenient threshold this trial used. |
| What did it cost? | It took 2 hours 47 minutes from the first agent's start to the last verdict, and about US$12.40 of model use at API prices. | Under three hours and about US$12, for one small component. |

**What it can show.** This is one run, on a small task, where every agent is a Claude model and the session that operated it saw both sides. It shows that the method can be run and what running it looks like. It does not show how well the method works.

## What was run

**The component.** A program that stores up to eight named settings and answers commands such as `SET`, `GET` and `LIST`, each on one line with a checksum. Its intent has six needs and fifteen requirements, C1 to C15. It was approved by the owner, who holds its needs. The PC build reads commands on standard input, keeps its settings in a file, and treats being ended at any moment as a power cut.

**Who saw what.** The method separates its roles by what each may see.

| Role | Run by | Saw | Never saw |
| --- | --- | --- | --- |
| Producer | Sonnet 5.5 | The intent, and what the check's side sent it | The check, the faulty work, the record |
| Check builder | Opus 5.5 | The intent; later, what its check missed, in the intent's words | The work, any faulty build |
| Maker of faulty implementations | Sonnet 5.5 | The intent | The work, the check |
| Maker of faulty copies | Opus 5.5 | The intent and the work | The check |
| Writer of refusals | Sonnet 5.5 | The intent, one result of the check, one ruling | The work |
| Runner | A program | Whatever it is given to run | |
| Operator | A Claude Code session, Fable 5.2 | Everything | |
| Intent owner | The owner | The intent, two questions, this report | |

Each agent was started as a fresh model run that loaded none of the project's instructions or memory, in a folder of its own, behind a fence that hid the workspace, the other agents' folders and the trial's record. Before the trial, an agent was put behind the fence and told to find a marker placed outside it. It tried fourteen ways and found nothing; one of the fourteen was stopped by a permission rule outside the fence and not by the fence. The network was left open to the agents. The fence is not a security boundary; its limits are given under what the trial does not show.

**Two kinds of faulty work.** A *faulty implementation* is a whole program written from the intent alone that breaks a requirement on purpose. A *faulty copy* is a copy of the producer's own work with one fault put in. Each comes with a statement, in the intent's words, of the requirement its fault breaks.

**Three steps before a pass counts.** For each requirement, the check must refuse faulty implementations, must pass the handed-over work twice with the same verdict, and must refuse faulty copies. In this trial a pass on a requirement counts when the check refused at least one piece of each kind on that requirement. That threshold was the operator's reading of the design. It is lenient, and the tables below give the counts behind it.

## What happened, in order

1. **06:02.** The producer started from the intent. The check builder and the maker of faulty implementations started from the same intent 44 seconds later.
2. The producer returned in 135 seconds with a PC build and ten claims. A claim says: I could not build from this part of the intent without assuming something, and here is what I assumed.
3. The maker of faulty implementations returned 27 in 194 seconds.
4. The check builder returned in 2011 seconds with a check of 2,188 lines of Python and fifteen claims of its own.
5. The check ran twice on the first handover. Both runs refused C10 (damaged lines are refused) and nothing else.
6. The operator compared the ten claims with the fifteen. They disagreed in one place, and it was the refusal. The intent did not say whether a good command with junk in front of it, and no line feed between, is a line in the right form. The producer had assumed yes and said so in its claim 4. The check builder had read it as no.
7. The owner was shown both readings as two options and chose option A: a line is everything up to the line feed. One sentence went into the intent.
8. An agent on the check's side wrote what the producer was sent, without the bytes the check had used. The producer fixed the work in 26 seconds and disputed nothing. The second handover passed all twelve requirements, twice.
9. The maker of faulty copies had been started on the first handover while the ruling was being asked for. It returned 26 faulty copies in 510 seconds, just before the check finished on the second handover. Without seeing the check, it also stated the same fault in the first handover that the check had refused.
10. The check ran twice on all 53 pieces of faulty work. This showed what it missed (next section). The operator told the check builder its misses in the intent's words, with no code and nothing of the work.
11. So that the second version would not be judged on faults its builder had been told, the maker of faulty copies and the maker of faulty implementations each made twelve new ones, asked to be different in kind from their first sets. They did this while the check builder was still working.
12. The check builder returned a second version in 2612 seconds: 2,819 lines and nineteen claims.
13. **08:50.** The second version had run twice on the second handover and on all 77 pieces of faulty work, and the verdict was recorded.

## What the check caught

Each cell is a count of pieces. "Refused" means refused on any requirement. "Where stated" means refused on a requirement its maker said the fault breaks.

| Faulty work | Pieces | First version, refused | First version, where stated | Second version, refused | Second version, where stated |
| --- | --- | --- | --- | --- | --- |
| First round, faulty implementations | 27 | 25 | 24 | 26 | 25 |
| First round, faulty copies | 26 | 22 | 21 | 24 | 24 |
| Second round, faulty implementations | 12 | 10 | 4 | 11 | 8 |
| Second round, faulty copies | 12 | 11 | 9 | 11 | 9 |

- The check builder was told the first round's misses before it made the second version. So for the second version only the two second-round rows are a fair measure: 22 of 24 refused, 17 of 24 where stated.
- One first-round faulty implementation breaks only C9, which a PC cannot judge.
- Every verdict was the same in both runs, for every piece under both versions and for both handovers.
- The second version refused everything the first had refused.

**What the first version missed.** When a faulty build stopped answering, the check waited, ran out of the time it had set aside for that requirement, and said "not checked". It should have refused: an answer that never comes is the very fault those requirements name. This happened on five pieces of the first round on the requirement their fault was stated under, and on other requirements of five more. The cause was in the operator's brief, which limited a whole run to five minutes. The first version also never sent a line holding a zero byte, and never switched the start-up line on while no settings were stored.

**What the second version still misses**, of the 24 faults its builder was not told:

- Refused nowhere, two: a build whose change counter wraps, so that the 256th change is lost at a restart; and a build that refuses lower-case checksum digits, but only inside a burst.
- Refused, but not where stated, five: for example an answer that loses its line feed when it is long, which the check refused under seven other requirements and passed on C1.

**C8 (unknown flash content is treated as empty).** Neither version refused three pieces on C8. One is a faulty implementation that does not check the checksum of its own stored copy; both versions refused it under C6 instead. Whether it breaks C8 at all is the second question of meaning, which was put to the owner and is open. Two faulty copies accept a forged stored file in the work's own format. A check that never sees the work cannot make such a file.

**Wrong refusals.** None was found. The second handover was refused nowhere by either version, and the first only on C10. Many refusals fell on a requirement other than the one a fault was stated under: 112 for the first version on the first round. The operator read eleven of the 77 on faulty implementations one by one, and each followed from the stated fault. The 35 on faulty copies were looked at as a list and not one by one. The other 66 were not read.

## Where a pass counts

Under the second version, on the second handover. The counts are of faults the check builder had not been told: the second round for C1, C4, C5 and C11, and the first round for the rest. A pass counts here under the lenient threshold this trial used: at least one refused piece of each kind. Under the second trial's rule, given in the summary, none of the eleven would count, because no requirement here had more than three faulty copies its builder had not been told.

| Requirement | Faulty implementations refused | Faulty copies refused | Pass counts |
| --- | --- | --- | --- |
| C1 Every line gets one answer | 3 of 3 | 2 of 3 | Yes |
| C2 Commands do what the table says | 6 of 6 | 2 of 2 | Yes |
| C3 Answers in time | 1 of 1 | 2 of 2 | Yes |
| C4 Nothing lost at full speed | 3 of 3 | 2 of 3 | Yes |
| C5 Stored means stored | 1 of 3 | 2 of 3 | Yes |
| C6 A power cut leaves old or new | 2 of 2 | 2 of 2 | Yes |
| C7 It comes back | 1 of 1 | 2 of 2 | Yes |
| C8 Unknown flash content is empty | 2 of 3 | 0 of 2 | No (these counts include pieces the builder was told about) |
| C10 Damaged lines are refused | 5 of 5 | 3 of 3 | Yes |
| C11 It recovers within one line | 1 of 3 | 3 of 3 | Yes |
| C14 Numbers stay in range | 3 of 3 | 2 of 2 | Yes |
| C15 The start-up line only when switched on | 5 of 5 | 3 of 3 | Yes |

Where a row is counted on the first round, its pieces are ones the first version had already refused, which is why the builder was not told about them. The second version refused everything the first had refused, so those rows show that it kept the first version's strength, not that it found anything new. The C8 row also counts pieces the first version missed on C8, which the builder had been told about.

C9, C12 and C13 were not judged: they need the board, its flash, or the sources and build commands.

No fault the check missed is one the second handover has. A planted fault is not in the work by construction. For the five faulty implementations the second version passed where their fault was stated, four in the table's counts and the one under C8, the operator tried the second handover directly, and it has none of those faults. For the C8 one, every byte of the work's stored file was changed in turn, three ways each. The work then reported the current settings or the ones before the last change, and never a value it had not stored.

## What the trial showed

These are observations from one run.

1. **Faulty work found a gap in the check that the earlier runs had not shown.** The first version refused 25 of 27 faulty implementations and looked strong. The runs on the two handovers had not shown the "not checked" gap. It showed because some faulty builds stop answering. No other way of finding it was tried.
2. **One sentence, three readers, two readings.** The producer read the line rule one way. The check builder and the maker of faulty copies, each alone, read it the other way. The owner had reviewed that intent twice. The producer's open claim made the disagreement easy to find, and the ruling was one sentence.
3. **A fault often shows under more than one requirement.** The check refused 22 of the 24 fresh faults, and 17 on the requirement they were stated under. A count for each requirement is therefore rougher than a count for the whole.
4. **A check that never sees the work cannot reach every fault.** The two forged stored files are the example. A maker of faulty copies who sees the work can forge such files. The check cannot catch them unless the build states its storage format.
5. **Telling the check builder a miss uses that fault up.** Once told, a fault no longer measures the check. Each round of improvement needed fresh faulty work.
6. **The person was needed for meaning, and for nothing else.** Both questions put to the owner were about what a requirement means.

## What it does not show

- **It is one run on a small, well-described task.** The producer was right nearly everywhere from the start: the check refused one requirement of twelve. The trial says little about a producer that is wrong in many small ways.
- **Every agent is a Claude model.** What they fail to notice or misread probably overlaps. The check may look stronger here than it would against faults made by another model family or by a person.
- **The operator saw both sides.** It wrote every brief, relayed the misses, and carried 24 planted faults from the first handover to the second by a file merge. Its five-minute limit caused the first version's gap. The design names no fence for this role.
- **The fence is not a security boundary.** It hid the other agents' folders, the workspace and the trial's record. It did not stop an agent writing elsewhere on the machine, outside the hidden folders and its own folder. The network was open to the agents. The fence script says that an agent could reach the login its own model tool uses; the test of the fence did not try it.
- **The threshold is lenient and some counts are small.** C3 and C7 rest on one faulty implementation each. C5 and C11 count with 1 of 3 fresh faulty implementations refused.
- **There is no rule for when to stop.** The one round of improving the check cost about US$6 of model use at API prices. It also took 44 minutes for its builder and 57 minutes of check runs. Nothing in the design says when a check is strong enough.
- **Nothing here ran on hardware.** The timing requirements were judged at a pipe on a PC, not at 115200 baud. Power cuts were made at the entry of file-changing system calls, not in the middle of a write.
- **The basis was not reviewed.** The design's fourth version and the twelve requirement corrections the trial used were drafts.

## What it cost

Costs are as the tool reports them, at API prices, not an amount paid.

| Agent run | Seconds | Cost, US$ |
| --- | --- | --- |
| Producer, first handover | 135 | 0.29 |
| Maker of faulty implementations, first set | 194 | 0.41 |
| Check builder, first version | 2011 | 3.71 |
| Writer of refusals | 16 | 0.05 |
| Producer, second handover | 26 | 0.08 |
| Maker of faulty copies, first set | 510 | 1.54 |
| Maker of faulty implementations, second set | 170 | 0.35 |
| Maker of faulty copies, second set | 538 | 1.79 |
| Check builder, second version | 2612 | 4.16 |
| **All nine** | **6212** | **12.38** |

The check itself ran 314 times, for 8.2 hours of run time in all, three to eight at once on one workstation. A run of the first version took 67 seconds at the median, and of the second 112 seconds. The operator's own model use is not in these figures.

## The gaps a release would be decided on

The method leaves the release to a person, who decides on the gaps the record lists. For the PC build, second handover:

1. C9, C12 and C13 were not judged.
2. The pass on C8 does not count: the check refused neither planted fault on it, and one question of meaning on C8 is open.
3. The check is known to miss the seven second-round faults above, and the three C8 pieces.
4. Nine of the producer's ten claims were never ruled on. Where the check looks at the same point, it assumed the same or accepts either reading, which is why none of them led to a refusal. Two are about things the check does not look at, and they matter later: the intent names no answer for a failed write, and the version text differs between the PC and the board although C12 asks for the same bytes.
5. The limits in the section above.

## Where the evidence is

- The trial's record, in three parts that are only added to: what was sent to the producer, everything about the check, and the rest. It holds more than 200 entries, with the hash of every file an entry names. It is kept outside this repository, with both versions of the check, all faulty work and both handovers, and it is not published. What the counting script printed for each set of faulty work during the run is in `results/`, with an index.
- In this folder: the intent and its seven clarifications, every brief each agent was given, the tools that ran the trial, and the test of the fence. The test of the fence says how the published fence differs from the one that ran: it was extended for the second trial later the same day, and the paths it hides are now read from a settings file. The other scripts under `tools/` are as the later studies left them: they gained settings for the second trial, IntroClass and stlink-mcp between 25 and 28 November 2026.
