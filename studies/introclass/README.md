---
kind: record
status: current; the plan of a study that ran on 27 and 28 November 2026. The question, measures and rules are as fixed before the run. They were written and committed before any seat of this study was started. Each change made during the run is a dated note. One departure that was not entered during the run is given in a note marked as added after it. The results are in the report. Edited for publication on 29 November 2026 without changing a rule or a measure.
standing: "What the IntroClass study is, why it follows the two trials, how it is run, and what is fixed before it runs. Binding on any session that runs a step of it. It runs the method (then called Independent Verification) as updated on 27 November 2026 (the requirements as drafted that day and the design's sixth version). The commit of the method is entered in the study's private record at the start of each assignment."
---

# The IntroClass study: does strength on invented faults predict what a check catches of real ones?

**Names.** On 30 November 2026 some of the method's words were renamed, after this study ran. The briefs, the result files and the scripts are records of what ran and keep the earlier words: wrong version (now faulty implementation), planted copy (faulty copy), planter (maker of faulty copies), maker of wrong versions (maker of faulty implementations), untold fault (undisclosed fault), starting point or base (original), countable (eligible), shown strength (strength), real catch (real fault detection), assumed reading (assumed meaning), kept check (existing check), hand (party), really faulty (known-faulty) and really right (known-correct). The roles were renamed the same day, and the records keep their earlier names too: holder of the needs (now intent owner), person who answers for a release (release approver), party that rules on disputes (arbiter), party that checks the intent (requirements reviewer), party that takes the sample (spot-checker), checker of the record (record auditor) and whoever sets the parties to work and moves files (blind relay). In this study "runner" is the program that ran the checks, and it keeps that name.

## Why this study

The method lets a pass count only where the check has refused faulty work. In both trials every piece of faulty work was invented by a model. Nothing has shown that a check which refuses invented faults also refuses the faults people really make. If it does not, the method's counting rule measures the wrong thing.

On 27 November 2026 the owner was asked what would make the first public version more rigorous. He chose IntroClass as the next step, run with the updated method.

## The material

IntroClass is a public benchmark of small C programs written by students in an introductory course. Its source is ProgramRepair/IntroClass on GitHub, at commit `897fd9ca7`, under a BSD licence. It is described in Le Goues and others, "The ManyBugs and IntroClass Benchmarks for Automated Repair of C Programs", IEEE Transactions on Software Engineering, 2015. The student programs, the reference programs and the tests are the benchmark's. Where this study's files quote its inputs or outputs, those are the benchmark's too, under its licence. The benchmark is kept outside this repository.

| Assignment | What the program does | Student versions | Fail at least one of the benchmark's tests | Pass all of them |
| --- | --- | --- | --- | --- |
| checksum | A simple checksum of a string | 69 | 52 | 17 |
| digits | The digits of an integer | 236 | 204 | 32 |
| grade | The letter grade for a score | 268 | 228 | 40 |
| median | The median of three numbers | 232 | 205 | 27 |
| smallest | The smallest of four numbers | 177 | 165 | 12 |
| syllables | The syllables in a string | 161 | 144 | 17 |
| All | | 1,143 | 998 | 145 |

The counts are from each version's `metadata.json`, read on 27 November. For each assignment the benchmark gives a reference program, 13 to 18 tests, and its own rule for deciding whether an output is right. That rule looks for the answer in the output and ignores the rest. The benchmark gives no written specification beyond one line.

**Corrected here:** on 26 November the operator told the owner that each assignment has a written specification. It has not. The intent of each assignment is written for this study, as below.

## How it is run

For each of the six assignments, the method as updated:

1. **The intent.** A seat that sees the reference program and the benchmark's rule for a right output, and nothing else of the benchmark, writes the intent: needs, what it does not do, the interface with the range of inputs it covers, and requirements. It first answers the list of questions in `intent-questions.md`, which is published beside this plan. The reference program stands for the intent owner: whatever it does inside the stated range of inputs is what was meant.
2. **Work and checks, apart.** A Claude producer and a Gemini producer each build the program from the intent. A Claude check builder and a Gemini check builder each build a check from the intent. Each writes down every reading it had to assume.
3. **Readings compared.** A seat compares the four lists. Where builders disagree, a seat that can run the reference program rules, and the ruling goes into the intent. Where they agree, the reading stands and is listed. The owner is given both lists and may overrule any of them. None is expected to need him.
4. **Faulty work.** After the rulings, a Claude and a Gemini maker of faulty implementations each write an original program and faulty implementations from the intent. A Claude and a Gemini maker of faulty copies each plant faults in copies of each producer's work, and state any fault the work already has. Every requirement has faulty work.
5. **Both checks decide.** A piece of work passes a requirement only if both checks pass it. Every run is made twice.
6. **The students' versions.** Every student version is built and run under both checks, twice, as if each were a producer's handover.
7. **The judge.** A separate seat builds a judge. It sees the intent, the reference program and the benchmark's rule, and never a check, a work or faulty work. The judge runs a version and the reference on many inputs inside the intent's range and compares them by the benchmark's own rule.

Models are as in the second trial. Sonnet 5.5 and Gemini 4 Hydrogen are used for producers and makers of faulty implementations. Opus 5.5 is used for check builders and Claude makers of faulty copies, Gemini 4 Carbon for Gemini check builders, and Hydrogen for Gemini makers of faulty copies. Opus 5.5 is used for the intent, the comparison of readings, the rulings and the judge. Every seat runs behind the fence.

**Changed before the run, 27 November.** The Gemini service has a usage limit. Under it, Carbon can be run about once in five hours, and six assignments need up to eighteen runs of a Gemini check builder. So a Gemini check builder runs on Carbon where the limit allows a Carbon run, otherwise on Gemini 4 Argon, otherwise on Hydrogen. A Gemini producer or maker of faulty work runs on Hydrogen, otherwise on Argon. The study's private record names the model of every run, and the table says which model built each check.

The whole run is started by one script, `tools/ic.py`, one step after another for each assignment. One assignment, checksum, is started ahead of the other five. This way a fault in the script shows on one assignment before it affects all six.

**Changed during the run, 27 November, 09:40.** On the first assignment the judge gave no verdict on 72 of 74 pieces. The operator's script ran twelve judge runs side by side, and each of them starts sixteen programs at once. The machine's load figure passed 150, and every run ended at its 300 second limit. Alone, one judge run takes 32 seconds and passes the reference on every requirement. So judge runs are now made two at a time across all assignments, with a limit of 1,500 seconds, at a lower priority. A judge result in which every run ended at its limit is kept aside, and the run is made again. Check runs are made eight at a time, not twelve. No verdict of a check is discarded. As a control, the student versions of the first assignment are run once more under both checks with the machine quiet. The two sets of verdicts are compared in the report. The five assignments already running are moved to the corrected script before their student versions are run.

**Changed during the run, 27 November, 11:20.** Two things were learned from the first assignment and the Gemini queue. First, the first assignment's judge took 87 minutes for 74 pieces at two at a time. 1,074 student versions remain, which is about 24 hours. So judge runs are now made three at a time. This keeps the machine's load figure near five sixths of the machine's processors, and it keeps the run inside the stop. Second, the Gemini service's usage limit is one limit that Carbon, Argon and Hydrogen share, not one for each. At 09:43 all three stopped at the same time. They reported the same limit and the same time for it to reset, after about five Carbon runs in the five-hour period over which the limit is counted. So the fall-back from Carbon to another Gemini model gains nothing. A Gemini seat that stopped waits for the limit to reset and is then taken up again. Because of this, the Gemini seats of the five remaining assignments take about two more of those five-hour periods.

**Changed during the run, 27 November, 18:35.** The load spoiled results a second time, and this time it spoiled verdicts of checks. The five assignments were still on the older script for the step that runs the faulty work, and that step has no shared limit. Three of them reached that step together, with student runs beside them. The machine's load figure passed 160, far above its number of processors. The evidence that verdicts were spoiled is in the results themselves. Makers' original programs that passed every requirement on a quiet machine were refused on every requirement, and many verdicts differed between a piece's two runs. All five were stopped at 18:33. For each of them, every result of faulty work, corrected originals and student versions is kept aside, not deleted, and the two steps are made again. The first assignment's results are kept. Its runs were made alone, its originals pass, and its control came back the same.

Three things change in the script, so that this cannot happen silently again. No piece is started while the one-minute load figure is above 20, and pieces start six seconds apart. After the faulty work, and again after the student versions, the programs known to pass are run once more under new names. If one no longer passes, the step stops and its runs are not used. The number of pieces running at one time can be lowered while the run is going.

**Changed during the run, 27 November, 21:50.** Since the restart the one-minute load figure has stayed at a median of 8 and never above 17. The first assignment to finish its faulty work again passed the check on known-good programs. At that pace the judge's runs, about 1,100 pieces twice each, would take a full day. So from now no piece is started above a load figure of 28, not 20. That still leaves fewer running programs than processors. Three judge pieces may run at a time, not two. After an assignment's judge runs, the reference and both works are run under the judge once more, and the step stops if one no longer passes. A power failure is also recorded here. The machine lost power at about 18:44 on Friday 27 November, and the run stood still until 20:13. Five empty result files were set aside, and nothing else was lost. The owner said it was a power failure.

**Changed during the run, 28 November, 06:30.** The load figure is the wrong thing to limit. Overnight it had a median of 48 and peaks near 190 while the judges ran. The limit on it held back new pieces so much that only about 50 pieces an hour were judged. It was measured with the limit off and three judge pieces running. The load figure read 146, and 69% of the processors were idle. The figure also counts the many short-lived sandboxes that wait a moment in the kernel while they are set up. So from now the limit is on processor use. No piece is started while more than 60% of all processors were in use over the last two seconds. Four judge pieces may run at a time. Processor use is logged every 30 seconds beside the load figure. This does not settle whether the verdicts made overnight are sound. The evidence so far is this. The known-good programs passed after every assignment's student runs, and under one judge in the middle of its runs. A control follows when the judges are done. A sample of student versions from each assignment is run again under both checks and the judge on a quiet machine, and every verdict is compared.

**Changed during the run, 28 November, 06:45.** The cause of the slow judge runs and of the high load figure is found. The runner started every single program run in a sandbox of its own, so that work under check cannot read the check. A judge starts a program about three thousand times for one piece. That many sandboxes a minute queue up inside the kernel while the processors stand idle. This was tried on three student versions already judged. With the built program started directly, a judge run takes 4 seconds, not 35 to 39, and gives the same verdict on every requirement. So the judge's runs are now made that way. Each piece is still built in a sandbox, and the built program is then started directly inside the runner's fence. This is done for the judge only. The judge is not a check of the method, and nobody changes a student's program in answer to it. The deciding checks keep a sandbox for every start, because there the separation matters. All judge runs of the five assignments made so far are kept aside and made again this way, so that every judge verdict comes from one set-up. The verdicts made both ways are compared, piece by piece, as a control. The first assignment's judge runs are made again in the same way and compared too.

**After the run, 28 November.** The last judge run ended at 08:19 and the controls at 09:36. The judge's verdicts made both ways were compared on 474 pieces: 2,662 the same and 7 different. Each of the 7 is a verdict whose two runs had disagreed the first way and that passes the second way. A sample of 30 student versions from each of the five later assignments was run again under both checks on a quiet machine: 1,680 verdicts the same, none different. One analysis was added that the plan did not fix beforehand, and the report marks it so. Every one of the benchmark's own tests was run on every student version on the study's workstation. The reason is that 24 versions that the benchmark's record calls faulty are passed by both checks and by the judge. The results are in the report, and the outputs of the counting scripts are in `results/`.

**Added after the run, on 29 November 2026, and not entered during it.** In step 3 the run departed from this plan. The seat that rules, standing in for the intent owner, ruled on every point, whether the builders had agreed on it or not. The owner was not given the lists. The report gives the counts, and the rulings are in `results/rulings-<assignment>.txt`.

## What counts as a real fault

A student version is **known-faulty** if it fails at least one of the benchmark's own tests, as its `metadata.json` records. It is also known-faulty if the judge finds an input inside the intent's range on which it and the reference differ by the benchmark's rule. It is **known-correct** if neither holds. Both parts are reported apart.

## The measures, fixed before the run

For each check alone, and for the two checks of an assignment deciding together:

- **Strength.** Of the invented faults that can be counted, the share it refuses on the requirement the fault was stated under. This is given for faulty implementations and for faulty copies apart, and by which family made them.
- **Real fault detection.** Of the known-faulty student versions, the share it refuses on any requirement.
- **Wrong refusals.** Of the known-correct student versions, the share it refuses.
- **Escaped defects.** Among student versions that it passes on every requirement, how many are known-faulty, and whether every one of those passes counted under rule 2 below.

**The question is answered by putting strength beside real fault detection** for the twelve checks and the six pairs, in one table, in order of strength.

- It **supports** the counting rule if checks with higher strength have higher real fault detection, and no check that meets rule 2 on every requirement lets through more than a quarter of the known-faulty versions.
- It **counts against** the rule if a check meets rule 2 on every requirement and still lets through more than a quarter of them, or if real fault detection does not rise with strength at all.
- It **says little** if every check refuses nearly everything of both kinds. These programs are small, and that may well happen. The report will then say so.

Twelve checks are few. The table is reported as it is, with no statistic laid over it.

## Rules fixed before the run

1. **A verdict repeats or it is not used.** Every run of a check on a piece is made twice. Where the two differ, the piece counts as neither refused nor passed on that requirement, and is reported apart. Many student versions behave differently from run to run, and the benchmark marks them.
2. **When a pass counts.** As in the second trial: the deciding checks together have refused at least three quarters of the eligible invented faults stated under that requirement, of each kind, with at least six of each kind.
3. **A refusal counts only where the original passes** the same check on that requirement. Makers' original programs are run first. Each maker is sent the refusals of its original in the intent's words, and corrects it before making faults.
4. **No round of improvement.** Each check is judged as first built, after the rulings.
5. **A fault the work already has**, stated by a maker of faulty copies and seen when its input is run, is sent to both check builders in the intent's words. The checks then refuse it, and the producer is sent the refusal.
6. **The operator is fenced.** Stages are started by script. What a seat is sent from another side is written by a seat, not by the operator. The operator reads counts and logs. Each time it opens a work, a check, a faulty piece or a student version, the record says what and why. Any change to this plan during the run is entered in the record, with its reason, before it is made.
7. **Student versions are never shown to any seat** except the runner. No check builder and no maker of faulty work learns anything about them.
8. **The stop.** If the table is not complete by the evening of Sunday 29 November 2026, what exists is reported as it stands.

## Where this run differs from the design's sixth version

- **Assumed meanings.** Only producers and check builders record the meanings they assumed. Makers of faulty implementations build after the rulings and record none, where the design asks all three to (D60).
- **Approval of the intent.** No person approves the intent, and no separate party checks it before use. The reference program stands in for the intent owner (D28, D64).
- **Whole-system assessment.** None is recorded. These programs belong to no larger system (D29).
- **A trial of the scripts.** Before the run, the operator ran five student versions of one assignment under a stand-in check that asks one question. This was to try the build and run steps. The operator saw what those five print for one input. No seat was given anything from it. After the run began, the operator read one student version's `metadata.json` of the assignment smallest, to learn the file's shape for the counting script. The operator saw that version's recorded outputs on the benchmark's tests. No seat was given anything from that either. It is entered in that assignment's record.

## What this study cannot show

- Six small programs from one course. Nothing about large work, firmware or other kinds of fault.
- The benchmark is public and well known. A model may know these assignments, and even these students' mistakes, from its training.
- The intent was written from the reference program. A real intent comes from a person's needs.
- The owner's time is not exercised: the reference program stands in for him.
