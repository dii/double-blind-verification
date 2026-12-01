---
kind: measurement
status: current; the study's report, published with version 0.1
standing: "What happened when the method (then called Independent Verification) was run on one part of an existing public project, stlink-mcp, on 28 and 29 November 2026, against the question, measures and rules fixed in the plan (`README.md`) before the run. A measurement under the conditions it names. It does not show that the method works in general, and it does not test whether hiding the check from the producer matters."
conditions: "One run of each step, 28 to 29 November 2026, on one workstation that other work shared. One project by one author, who also holds the needs and made the later fixes. Code as of commit cf6b9cf (4 October 2026) and 15 later commits: the one before and the one of each of seven fixes, and release 0.9.0 (4082f46). Four tools, 26 requirements, stand-ins for the vendor's tools. Claude seats on Opus 5.5; Gemini seats on Gemini 4 Carbon and, for one maker of faulty copies, Gemini 4 Hydrogen. No producer: nothing was built, refused and fixed."
---

# The stlink-mcp study, first cut: report

## Words used

- **The method** under study decides whether work is accepted by a check that the maker of the work (**the producer**) cannot see. This study has no producer. It asks only what such checks would have said about code that already existed.
- **The tool:** stlink-mcp, a public server that lets an AI agent program, run and inspect a microcontroller board through a debug probe. **The starting point** is its code on 4 October 2026, the day its needs were first written down. **The release** is version 0.9.0, 48 commits later.
- **The first cut:** four of its tools that only read (list the probes, report the board's state, read memory, read the fault status), what any tool does with bad arguments and files, and what the server does with its settings at start-up.
- **The owner** wrote the tool, holds its needs, and made the later fixes. **The operator** is the session that ran the study. **A seat** is one fenced run of a model in one role. It sees only what it is given. **A fresh reader** is a model run that has seen nothing of the study but the files it is handed. **The helper** is a model run that listed the tool's past defects from its history.
- **The intent:** 26 numbered requirements for the first cut, T1 to T26, written by a seat from the public material of 4 October and approved by the owner. **A ruling** is the owner's answer on a point the material did not settle. He ruled twice: on 20 points before the checks were built, and on 34 points the builders raised. "After the rulings" below means after the 34.
- **A check:** a program that talks to the server as a client, gives it stand-ins for the vendor's tools, and says pass or refuse for each requirement. Two were built, one by a Claude model and one by a Gemini model. A check gives its **reasons** for a refusal as text. The Gemini-built check prints one reason for a requirement. The Claude-built check prints up to three and the number of the rest.
- **A faulty copy:** the starting point's code with one fault put in on purpose by a **maker of faulty copies**, a seat that sees the code. **Eligible:** a faulty copy is eligible to count for a check only where that check passes the starting point on the requirement the fault was planted under. **Stated faults:** faults the makers of faulty copies say the starting point already has.
- **A mapped defect:** a defect fixed after 4 October that the fresh reader placed inside the first cut and under one requirement.
- **A verdict repeats** when both runs of a check give the same answer. One that does not repeat is not used.

The requirements this report names:

| | Requirement |
| --- | --- |
| T1 | Every result keeps the result contract (a status, a verdict and a cause) |
| T3 | The server writes one trace line for each call |
| T5 | The programmer goes through ST's sharing server only while that server runs |
| T6 | Bad arguments are refused before any probe is touched |
| T7 | The reading tools never halt or reset the target |
| T9 | Unreadable probes are counted, not dropped |
| T10 | The board-state tool identifies the part and says which access port it used |
| T11 | The board-state tool resets only after a connect without reset fails, and says so |
| T12 | The core's state comes from its status register, never by halting it |
| T13 | Program-counter samples are placed in the source when a program file is given |
| T21 | A variable read is verified only against the program file the target is running |
| T16 | A bad setting or board file stops start-up with its reason |
| T17 | The debug interface is the one asked for, and is reported |
| T18 | A memory read never returns words that were not read |
| T22 | Registers are decoded only with register description files that agree |

## Summary

| What we wanted to learn | What happened | How it turned out |
| --- | --- | --- |
| Would checks built from the intent have refused the old code on the later-fixed defects? The intent was written from the public material of 4 October and the owner's rulings. The builders also had names and forms taken from the code. | Six later-fixed defects are inside the first cut. For three more it could not be told. Five of the six break a requirement, and both checks refuse the starting point on those requirements: 3 of the 4 defects whose need was written on 4 October, and both of the 2 that break a requirement only because of a ruling. The sixth (102, placed with some doubt) breaks none and cannot be refused. The plan's measure is that the same requirement passes right after the fix. By that measure a catch is confirmed for one defect (94). What the checks print shows it for two more (95, 90). For 98 and 105 no catch is shown. | Partly: the plan's measure confirms a catch for one defect, and what the checks print shows two more (a reading added after the results, which decides nothing). |
| What does the rule fixed before the run say? | "Says little." Not "supports": by the plan's measure the refusal goes away at the fix for one of the four defects whose need was written. Not "counts against": judged against the intent as it stood, no refusal of the starting point outside the mapped requirements was judged wrong. Two of the Gemini-built check's are not settled, after the rulings (three after the stated faults, besides that version's T5 refusal, which the operator takes for the check's own fault). With the mapped refusals counted as right, no way of adding the two checks gives more wrong than right. This rests on fresh readers' judgement in place of the owner's, which the plan named, a change not entered in the plan beforehand (incident 9). | Neither support nor evidence against, by the plan's own rule. |
| How strong are the checks on planted faults? | Counting for each check only the copies eligible for it, the Claude-built check refuses 105 of 114 and the Gemini-built check 79 of 84. The project's own tests catch 84 of those 114 and 58 of those 84. Over all 156 copies, 111 are refused by at least one check on some requirement that check passes at the starting point, and 111 are caught by the project's tests. The comparison is not even-handed (see [Planted faults](#planted-faults)). | The same total as the project's tests over all 156 copies, 111 each, with different copies caught; on the copies eligible for each check, the checks refused more. The comparison is not even-handed. |
| How much of the released code do the checks refuse? | The Claude-built check refuses the release on 6 of 26 requirements, the Gemini-built check on 9. The readers did not judge the release. The operator matched each release refusal's first printed reason to one of the 16 judged on the old code, in two cases to one judged from the other check's text. By that matching, all six of the Claude-built check's rest on a reason where the code broke the intent; for the Gemini-built check six do, and three are not settled. | By the operator's matching, which the readers did not judge, most rest on a reason where the code broke the intent; three are not settled. |
| What changed after the owner's 34 rulings? | Not which mapped requirements are refused at any commit. Refusals of the release went from 3 to 6 and from 5 to 9. | The mapped refusals did not change, and refusals of the release rose. This shows what came after the rulings, not what each ruling caused. |
| Do the makers of faulty copies, who see the code, name the same defects? | The operator found each of the five mapped defects in the list of at least one maker of faulty copies. Nothing more is shown by that, and it is not one of the plan's measures. | Nothing more than that it happened; it is not one of the plan's measures. |

## What was run

| Step | What happened |
| --- | --- |
| Intent | A seat wrote 26 requirements and 36 open points from the public material. The owner approved the intent and ruled on 20 points, all as suggested. He named no answer as shaped by a later fix. |
| A path from the code to the builders | The other 16 points were names and forms that only the code holds. A seat that sees the code wrote an interface reference for them. The operator read it first and changed four places, so that it says nothing on what the server does where meaning is at stake. This is in the study's private record. Both builders got it, and two later rulings make the checks rely on it. |
| Checks | Two builders, 87 minutes (Claude Opus) and 47 minutes (Gemini Carbon). |
| Points and rulings | A seat merged what the builders had to assume into 34 points. The owner found the page hard to read and asked which suggestions to challenge. A fresh reader on Opus answered. A second reader on Gemini Carbon then answered with the first reader's answer in hand, so it is a second opinion and not an independent one. The operator checked three outside facts on the web and wrote one recommendation. The owner accepted it: 23 points as suggested, 11 different. Both builders followed. |
| Faulty work | Two makers of faulty copies made 78 copies each, three for each requirement, and listed stated faults (nine and six statements). |
| Mapping | Before any check ran on the code, a fresh reader sorted the 19 later-fixed defects. The operator checked in git that the code said to carry each defect was in the starting point. It was, for all but defects 91 and 108. For most of defects 96 to 103, which commit brought the defect in is the helper's inference from the fix's message. One defect (95) was tried directly: present at the starting point, gone at its fix. |
| Runs | The checks as built: twice each on the code at 16 commits, and not on the faulty copies. The checks after the rulings: twice each on the code and on the 156 faulty copies. 1,466 check runs of 54 to 107 seconds in all, counting the next step. All ended normally (`results/check-runs.txt`). |
| Stated faults | A seat that sees no code rewrote what the makers of faulty copies had stated as 12 faults, in the intent's words. Both builders got them and each added tests for 7, by the builders' own reports in the study's private record. Those checks ran on the code and the faulty copies again, and are reported apart. |
| Baseline | The project's own tests of 4 October on every faulty copy. On the starting point 831 pass, 1 fails for a reason of the set-up, and 46 are skipped. |

Seat runs (`results/seat-runs.txt`): 9 on Claude, US$23.11 at API prices, 3.2 hours. On Gemini, 5 rows on Carbon and 1 on Hydrogen, 2.9 hours together, 23.9 million tokens in and out (cached tokens included). Two of the 5 rows on Carbon are one build that a limit of the service stopped and that was taken up again. The first reader of the 34 points ran outside the seats (Opus, about 4 minutes, by the study's private record) and is not in that file.

## The defects inside the first cut

The numbers are the helper's labels. `results/defects.txt` gives each of the nineteen defects in one sentence, with the commit that fixed it. `results/defects-and-fixes.txt` says which fix removed which. `results/defect-mapping.txt` is the fresh reader's sorting.

| Defect | What it is | Requirement it breaks | Group in the plan |
| --- | --- | --- | --- |
| 94 | The probe listing drops the error lines when a probe is readable | T9 | need written on 4 October |
| 95 | A wrong install setting does not stop start-up | T16 | need written on 4 October |
| 98 | An exception inside a tool reaches the client, for example when the programmer times out in the board-state tool | T1 | need written on 4 October |
| 102 | An install without the debugger does not stop start-up | none: the owner's ruling stops start-up only when the programmer is missing. The reader was not sure of this one. | need written on 4 October |
| 90 | An unknown argument is dropped without a word | T6 | not written; raised by the intent author's question and ruled on |
| 105 | The board-state tool accepts a missing program file | T6 | not written; raised by the intent author's question and ruled on |

The reader could not tell whether three more (91, 93, 104) are inside the cut. The code with defect 91 was not yet there on 4 October. The other ten are outside.

## Real fault detection, on the plan's measures

Counted on the checks after the rulings (`results/counts-after-rulings.txt`). "Follows the fix" is the plan's measure: the same requirement passes on the code just after the fix.

| Defect | Refused at the starting point on its requirement, by each check | Follows the fix |
| --- | --- | --- |
| 94 (T9) | both | yes, for both |
| 95 (T16) | both | no: T16 stays refused to the release |
| 98 (T1) | both | no: T1 stays refused |
| 102 (no requirement) | neither | |
| 90 (T6) | both | no: T6 stays refused |
| 105 (T6) | both | no |

- **Totals.** Each check, and the two together, refuse the starting point on the mapped requirement for 5 of the 6 defects. By group: need written on 4 October, 3 of 4; raised and ruled on, 2 of 2; never raised, no defect.
- **What a refusal on the requirement does not show.** A requirement can be refused for several reasons. T16, T1 and T6 stay refused to the release for other reasons. So for 95, 98, 90 and 105 the plan's measures do not show that the defect's own failure was among the reasons. They also do not show that it went away.

## The rule fixed before the run

The rule: it **supports** the method if the checks together refuse at least half of the in-scope defects whose need was written on 4 October, and those refusals go away at the fix. It **counts against** if they refuse fewer than a quarter of them, or if more of the checks' refusals of the starting point are wrong than right. Anything between **says little**.

- **Refused:** 3 of the 4 defects whose need was written (94, 95, 98; not 102).
- **Do those refusals go away at the fix?** The plan fixes what that means: the same requirement passes on the code just after the fix. That holds for one (94). The support test is not met. If printed reasons were counted instead, 94 and 95 would be 2 of 4 and the test would be met. That is not the plan's measure, and the view below cannot reopen it.
- **Fewer than a quarter refused?** No. This test is not triggered.
- **More wrong refusals of the starting point than right?** No. The refusals outside the mapped requirements were judged against the intent as it stood by fresh readers, in place of the owner (section "Refusals outside the mapped defects", incident 9). The checks after the rulings are counted, as in the rest of this section.
  - The Claude-built check refuses the starting point on T3, T7 and T10 besides the four mapped requirements. On all three the code broke the intent. With the four mapped refusals, 7 right and none wrong.
  - The Gemini-built check refuses it on T3, T7, T10, T11, T12, T17 and T18 besides them. On T3, T7, T10, T11 and T17 the code broke the intent. On T12 the readers split, and on T18 they found the intent unclear. With the four mapped refusals, 9 right, none wrong and 2 not settled. Its version after the stated faults also refuses T13, T21 and T22: on T13 and T22 the code broke the intent, and on T21 the record cannot tell. That version also refuses T5, which the operator takes for the check's own fault (incident 3); it was not put to the readers.
  - The four mapped refusals are counted as right by the operator. Each prints a reason that the section "What the checks print" matches to the mapped defect (T6 for 90, T9 for 94, T16 for 95), or reasons the readers judged as breaking the intent (T1).
  - T17 is counted right because its printed reason, an error text with no result object, breaks the result contract (T1 and ruling P10). Whether the code falls back to the other interface, which T17 itself is about, the print does not show.
  - The plan does not say how two checks' refusals are added: each check alone, by requirement over both, or as a sum. None of these gives more wrong than right, and counting every unsettled refusal as wrong would not change that.
- **A refusal on a mapped requirement for another reason.** For T1, neither check prints defect 98 as a reason. On T1 the Claude-built check prints items 1 and 2 below, and the Gemini-built check item 1. On both the code broke the intent, so the refusal is right on its printed reasons either way.

**So the rule says "says little",** on fresh readers' judgement of the other refusals in place of the owner's.

## What the checks print, added after the results were seen

This view is not in the plan and decides nothing. It reads the reasons the checks print for the mapped requirements.

- **94:** both checks print it as the reason. The requirement passes from the fix on.
- **95:** both checks print it as the reason for T16 at the starting point. From the fix on, both print another reason.
- **90:** both checks print it as the first reason for T6. From the fix on, both print another one, and the Claude-built check's count of reasons falls from 35 to 27.
- **98:** neither check prints it as a reason for T1. The Claude-built check's count of reasons for T1 falls from 11 to 10 at the fix, which removed eight defects. It does not print which reason went. The Gemini-built check refuses a different requirement (T17) at the starting point. The reason is that the board-state tool answered with an error text and no result object when the programmer answered from a different probe. That refusal is gone from the fix on. Taking this for defect 98 is the operator's reading. The timeout the fix's message gives as an example could not be tried. The ruling on point 33, which the operator worded after seeing the first results, puts a vendor program that never exits outside this cut.
- **105:** the Claude-built check's count of reasons for T6 falls from 27 to 25 at the fix that removed 104 and 105. It does not print which went. The Gemini-built check prints one reason, and it is another one. A catch is not shown.

So printed reasons on the mapped requirement show a catch for 94, 95 and 90. The Claude-built check's counts of reasons change at fix commits only, at four of the seven (`results/counts-after-rulings.txt`, section 3b).

## Planted faults

Strength by requirement, for each check, is in `results/counts-after-rulings.txt`, section 5. In total:

| Counted on | Claude-built check | Gemini-built check | Refused by at least one check | The project's own tests |
| --- | --- | --- | --- | --- |
| Eligible copies, refused on the requirement the fault was planted under | 105 of 114 | 79 of 84 | 106 of 114 | 84 of the 114; 58 of the 84 |
| All 156 copies, refused on any requirement the check passes at the starting point | 107 | 83 | 111 | 111 |

- The comparison is not even-handed in two ways. On the eligible copies a check must refuse the planted requirement, while any failing test counts for the project's tests. And the eligible copies are chosen by where the checks pass the starting point.
- Of the 156 copies, 84 are caught by both a check and the project's tests, 27 only by a check, 27 only by the tests, and 18 by neither.
- By the plan's rule 2, a pass on a requirement counts when the two checks together refuse at least three quarters of at least six eligible copies. That holds on 17 of the 26 requirements. On 7 it cannot hold, because both checks refuse the starting point there. On 2, too few copies were refused (4 of 6 and 3 of 6). On 4 of the 17 (T5, T11, T12, T17) it depends on the Claude-built check alone.
- By the model family of the maker: of the eligible copies, the Claude-built check refuses 51 of 57 made by the Claude maker and 54 of 57 made by the Gemini maker. The Gemini-built check refuses 38 of 42 and 41 of 42, in the same order.

## Before and after the rulings and the stated faults

Requirements refused, of 26:

| Check version | Claude-built, at the starting point | Claude-built, at the release | Gemini-built, at the starting point | Gemini-built, at the release |
| --- | --- | --- | --- | --- |
| As built | 4 | 3 | 7 | 5 |
| After the owner's 34 rulings | 7 | 6 | 11, and T5 does not repeat | 9, and T5 does not repeat |
| After the stated faults | 7 | 6 | 15 with T5, which is in doubt; 14 without | 10, and T5 does not repeat |

- Which mapped requirements are refused or pass at each commit is the same in all three versions. Two of the five mapped defects (90 and 105) break a requirement only because of two of the owner's first 20 rulings, which are in every version.
- The builders changed their checks to follow the rulings. So the table shows what came after the rulings, not what each ruling caused. It has not been judged whether an added refusal is a real defect, a ruling that asks more than the tool does, or a fault of the check. The suggested answers came from seats and readers that had not seen the code. The recommendation the owner accepted, and the wording of the 11 different rulings, came from the operator. By then the operator had seen the first results and had read the lists of faults in the code that the makers of faulty copies had written.
- After the stated faults, no verdict and no faulty-copy count changed for the Claude-built check. It gives more reasons. The Gemini-built check refuses the starting point on T13, T21 and T22 as well, all for a path that starts with `~`. Its verdict on T5 repeats there as a refusal. That left it 66 eligible copies, of which it refuses 63. Its refusals on T13 and T21 are gone from the fix that removed defects 104 and 105. This may be defect 104, which the reader could not place.

## Refusals outside the mapped defects

The plan puts every refusal of the starting point or the release outside the mapped defects to the owner, as real defect or wrong refusal. The 16 were put to him on 30 November. His answers said what the tool should do from now on, which is a change to its intent and not a reading of the intent as it stood (incident 9). So each refusal was judged instead by two fresh readers, Opus 5.5 and Sonnet 5.5. Each had the intent with all its rulings (`results/intent-final.txt`) and a file that gives, for each refusal, a short label and exactly what the checks printed, with notes on the check versions and on how many reasons each check prints. They did not have the code, the owner's answers or the release. Each was asked, for each refusal: did the code break the intent as it stands, did the check go beyond it, is the intent silent or unclear, or can the record not tell? Each read twice (incident 9).

The list cannot be shown complete, because the Claude-built check prints at most three of its reasons and the Gemini-built check one. Items 1 to 7 and 9 to 12 are from the checks after the rulings; items 8 and 13 to 16 from the checks after the stated faults. Where the readers split, the table gives both answers. The verdicts counted are the readers' second round.

| # | What the code did | Requirement; check | Readers |
| --- | --- | --- | --- |
| 1 | With programmer output the server does not recognise, the probe listing answers "verified". | T1; both | Broke the intent |
| 2 | A value of the wrong type, or one the interface does not allow, gets no result object. | T1; Claude-built (at the release the Gemini-built check prints it too, on T6) | Broke the intent |
| 3 | The trace line does not name the probe when the tool picked the only one attached. | T3; both | Broke the intent |
| 4 | A memory read at a closed access port is refused without naming that port. | T7; both | Broke the intent |
| 5 | The board-state tool lists an access port among those that answered although no valid core identity was read on it. | T10; both | Broke the intent |
| 6 | A board file with an access port other than 0 or 1 is accepted. | T16; Claude-built | Broke the intent |
| 7 | With every setting valid, the server did not start, by the check's account. | T16; Claude-built | The record cannot tell |
| 8 | With a board file path that does not exist, the server writes two lines before it stops: a notice, then the stop message. | T16; Claude-built after the stated faults (at the release the Gemini-built check prints it too) | Split: broke the intent (Sonnet), the intent is unclear (Opus); the same in both rounds |
| 9 | After a connect whose core identity check failed, the board-state tool reports that connect's device ID as data. | T11; Gemini-built | Broke the intent |
| 10 | The core's state reads "not read" where the check expects "not seen running". | T12; Gemini-built | Split: broke the intent (Opus), the record cannot tell (Sonnet); in the first round both could not tell |
| 11 | A failed memory read still carries the words it did read. | T18; Gemini-built | The intent is unclear |
| 12 | The board-state tool answers with an error text and no result object when the programmer answers from a different probe. The operator reads this as defect 98. | T17; Gemini-built; starting point only | Broke the intent (the result contract) |
| 13 | A wrong-type value leaves no trace line. | T3; Claude-built | Broke the intent |
| 14 | The debugger port setting refuses the value 1 as "outside 1024 to 65000". | T16; Gemini-built | Broke the intent |
| 15 | With a program file path that starts with `~`, board_state reports the source tool's "No such file" in place of a source place; read_memory fails, its cause not shown. This may be defect 104, which the reader could not place. | T13 and T21; Gemini-built; gone at the fix that removed 104 and 105 | Broke the intent on T13; the record cannot tell on T21 |
| 16 | A register description file path that starts with `~` is not expanded. | T22; Gemini-built; still at the release | Broke the intent |

- **No reading found that a check went beyond the intent.** Where the owner on 30 November wanted something other than what a check demanded, on items 6 and 14, the check followed the intent as ruled on 28 November: on item 6 the ruling that an access port other than 0 or 1 makes a board file unusable, and on item 14 the ruling that the port setting is valid from 1 to 65535, which the code is stricter than. Item 8 is the one case where the readers split on whether the intent settles what the check demanded.
- **Where the record cannot tell,** the printed text does not show enough of the inputs or the cause to tell. For item 7 it shows nothing of what the server wrote.
- **Item 9** was put to the owner on 30 November as text from the failed connect in the result's list of errors. Both readers of the counted round found instead the device ID from that connect in a data field, which ruling P21 forbids ("Nothing read by a connect whose CPUID check failed, its device ID included, appears in the result as a fact"), and Opus added that the error texts alone would not break it, which Sonnet left open.
- In the texts the readers judged, item 2 is printed by the Claude-built check and item 8 by its version after the stated faults. An earlier version of this list gave item 8 to the Gemini-built check, and gave item 2 to both checks on T6.

The Gemini-built check's verdict on T5 is not on the list. The operator takes it for the check's own fault (incident 3). The four readings, the brief and the input are in `results/refusal-judgement/`.


## What the makers of faulty copies wrote down by reading

The two makers of faulty copies see the code and the intent. Their seat runs took 16 minutes (Claude Opus) and 7 minutes (Gemini Hydrogen). In that time each also planted 78 copies. The operator, not a fresh reader, matched their lists to the defects. It found each of the five mapped defects in at least one list. Their lists were not checked for wrong claims. The intent they read was shaped by the rulings of the person who made the fixes. This is not a measure of the plan. The study had no producer and does not test whether hiding the check from a producer adds anything.

## What it cost the owner

Three rounds on one Saturday. The first was the intent with 20 points; 26 minutes passed between the intent being ready and his approval, by the times in the study's private record. The second was 34 points from the builders, which he read and found cryptic. The third was one recommendation on 15 of them, which he accepted. The plan asked for his minutes. They were not measured. A fourth round, on Monday 30 November, put the 16 other refusals to him (incident 9).

## Incidents and departures from the plan

1. **The page of 34 points used the intent's codes without their meaning.** The operator's fault.
2. **The operator took part in the rulings after it had seen results.** It had run the checks as built, which the plan allowed. It had also read the lists of faults in the code that the makers of faulty copies had written and matched them to the defects. So it gave no view of its own when first asked. It then checked three outside facts on the web, chose between the two readers where they differed on three points, wrote the recommendation the owner accepted, and wrote the wording of the 11 different rulings.
3. **One verdict does not repeat.** After the ruling that both cases of T5 must be shown, the Gemini-built check listens on a network port itself. The server under check runs in a sandbox with its own network and cannot see that listener. Two runs side by side cannot both hold the port. This reading was written into the plan before it was tested. The test: that check, in its version after the rulings, was run alone on the starting point, twice. It refused both times for the same reason. The test is in the study's private record. In the version after the rulings its T5 verdict is used in no count. In the version after the stated faults it repeats as a refusal at the starting point and still differs at later commits. The table above counts it there and says so.
4. **The control after a batch was changed during the main runs.** The job was stopped at 18:12 on 28 November with 30 results done. The control was changed to compare requirement by requirement and to leave out a verdict that did not repeat. The change is in the study's private record of that hour. It was entered in the plan only on 29 November. With it, the starting point run again after each batch gave the same repeating verdicts.
5. **The checks as built were run on the code only.** The plan's note says they are run "on the same code". The operator read that as the 16 commits and did not run them on the faulty copies. This too was entered in the plan only on 29 November.
6. **The second reader was a Gemini model, where the plan names Opus for fresh readers,** and it saw the first reader's answer. The second reader and the operator's recommendation were entered in the plan only on 29 November.
7. Times of day in the plan's notes were guessed wrong three times and corrected. Other work used the workstation during the main runs; the control after each batch held.
8. **This report was wrong three times before this version.** Fresh readers found several faults. Among them: it left defect 102 out of the rule's count without saying so; it drew a conclusion from the rule before its last test was decided; it presented the view by printed reasons as a reading of the rule; it treated every refusal on a mapped requirement as right; and it gave one of the 16 other refusals to the wrong check and another to both.
9. **The refusals outside the mapped defects were judged by fresh readers, not by the owner.** On 30 November the owner answered each of the 16 as the tool's owner, saying what it should do. That is a change to its intent, kept in the tool's own record, and it cannot show whether the code of 4 October broke the intent as it stood. Two fresh readers judged that question instead. Their first brief gave a format example that happened to be the verdict on one item. Both readers noticed, and both were run again with a neutral example. The second round is the one counted; it differs from the first only on item 10. This was not entered in the plan before it was done.

## What this study cannot show

- Six in-scope defects from one project by one author. No rate can be read from six.
- The owner holds the needs, wrote the code and made the fixes. He ruled on the day knowing the fixes. The operator, which worded part of his rulings, had seen results and how the makers of faulty copies had read the code.
- No producer worked under these checks. The method's loop of refusal, fix and dispute did not run. Nothing here bears on hiding the check.
- The first cut leaves out everything that needs the debugger or a board.
- The models may know this public project.
- One run of each step.
- The readers who judged the 16 other refusals had the intent and the checks' printed text, with short labels. They did not have the stand-ins' recordings or the interface reference that ruling P9 says governs names and forms.

## For the method, as candidates for the owner

1. **A refusal should list every reason, each one named.** After the rulings one check printed three of up to 35 reasons and the other printed one. A fix could not always be matched to a reason. For two defects a catch could not be shown.
2. **One verdict for each requirement is too coarse on existing code.** When a requirement is refused for one reason, every other failure under it is hidden. After the rulings, 42 of the 156 faulty copies could not count for one check and 72 for the other.
3. **Existing code needs a step the design does not have.** Before the checks run, it must tell "the intent asks more than the code does" apart from "the code is wrong".
4. **Points for the intent owner go to him in plain words.** They are sorted by whether they change what the product must do. They come with a second opinion from a reader who has seen no result.
5. **A builder needs something real to try a check on.** A test built on a wrong idea of the sandbox went unnoticed until the runs.
6. **Each run gets its own private network,** so that runs side by side cannot collide.
7. **The rounds and points put to the intent owner are a cost of the method and should be counted.** Here: four rounds for four tools, with 20 points, 34 points, one recommendation on 15 points, and 16 refusals.
8. **A rule fixed before a run must say how it is counted.** It must say how two checks' refusals are added, and whether a refusal on the right requirement for another reason is a catch.
9. **A refusal raises two questions, and they go to different people.** Whether the work broke the intent as it stood is read from the documents, by someone who has not seen the answer to the second. Whether the intent is right is for the intent owner alone, and the answer is a change of intent, recorded as one. Asked both at once, the owner answered the second.

## Where the evidence is

The session that operated the study wrote this report, from the study's private record and the run's logs. `results/intent-final.txt` holds the intent with the owner's first twenty rulings and the later thirty-four. `README.md` holds the plan and its dated changes, with those entered after the fact marked as such. `results/` holds the following: the three counts files (`counts-before-rulings.txt`, `counts-after-rulings.txt`, `counts-after-stated.txt`); `seat-runs.txt` and `check-runs.txt`; `defect-mapping.txt` and `defects-and-fixes.txt`; `defects.txt`, the nineteen defects in one sentence each with the commit that fixed it; the lists of both makers of faulty copies (`planter-claude-already.txt`, `planter-gemini-already.txt`) and `stated-faults.txt`; the rulings on the builders' points (`rulings-on-builders-points.txt`) and both readers' answers (`points-first-reader.txt`, `points-second-reader.txt`); the final intent (`intent-final.txt`); the project's tests on each faulty copy (`project-tests-on-planted.txt`); and, in `refusal-judgement/`, the brief, the input and the four readings of the 16 other refusals, with their verdicts side by side (`verdicts.txt`). `briefs/` holds the briefs and roles given to the seats and readers. Counts of verdicts come from scripts whose output is kept in `results/`. Counts of rulings, of readers' points and of statements by makers of faulty copies were made by hand from the files named beside them. The checks, the faulty copies, and the operator's and the seats' entries are in the study's private record.
