---
kind: measurement
status: current; the study's report, published with version 0.1
standing: "What happened when the method (then called Independent Verification) was run on the six assignments of the IntroClass benchmark on 27 and 28 November 2026, against the question, measures and rules fixed in the plan before the run. A measurement under the conditions it names. It does not show that the method works in general, and no figure here may be quoted without its conditions."
conditions: "One run of each step per assignment, 27 to 28 November 2026, on one workstation. Six small C programs from an introductory course, 1,143 student versions, from the public benchmark IntroClass at commit 897fd9ca7. Claude seats: Opus 5.5 for intent, check builders, makers of faulty copies, rulings and judges; Sonnet 5.5 for producers and makers of faulty implementations. Gemini seats, through Google's Antigravity command-line tool: Gemini 4 Carbon for check builders, Gemini 4 Hydrogen for producers and makers of faulty work. The method as drafted on 27 November 2026 (requirements draft, design sixth version), with the differences the plan lists. The benchmark is public, so a model may know these assignments."
---

# The IntroClass study: report

## Words used

- **Intent:** a written statement of what a program must do, as numbered requirements. Here a model wrote each one from the benchmark's reference program.
- **Check:** a program that runs a piece of work and gives a verdict, pass or refuse, on each requirement. Each assignment has two. One was built by a Claude model and one by a Gemini model, each from the intent alone, without seeing any work.
- **Invented faults:** faulty programs made to test the checks. A **faulty implementation** is a whole program written with one stated fault. A **faulty copy** is a copy of a producer's program with one stated fault put in. An **original program** is the correct program a maker of faulty implementations starts from.
- **Strength:** the share of invented faults a check refuses on the requirement the fault was stated under.
- **The counting rule (rule 2 of the plan):** a pass on a requirement counts only if the checks refused at least three quarters of the invented faults stated under it, of each kind, with at least six of each kind.
- **Judge:** a separate program, built by another model from the intent and the reference. It compares a student's program with the reference on thousands of inputs. It is the study's measure of real faults, not a check of the method.
- **Known-faulty,** as fixed before the run: the benchmark's own record says the version fails one of the benchmark's tests, or the judge refuses it. **Known-correct:** neither holds.
- **Here:** on the one workstation the study ran on.
- **The benchmark's material:** the student programs, the reference programs and the tests are the benchmark's. So are the test inputs and the recorded results quoted in `results/escapes.txt`. The benchmark is IntroClass, from ProgramRepair/IntroClass on GitHub at commit 897fd9ca7, under a BSD licence.

## In short

| What we wanted to learn | What happened | How it turned out |
| --- | --- | --- |
| Do checks built from a written intent alone catch faults that people really make? | Both checks of each assignment, deciding together, refused 1,005 of the 1,029 student versions that count as known-faulty by the measure fixed before the run. | Good |
| Do they refuse work that is right? | Of 114 known-correct versions, in the five assignments that have any, neither check refused one. | Good |
| What got through? | 24 versions, 21 of them in one assignment. All 24 count as faulty only by the benchmark's record. This was looked at after the tables, outside the plan. Run here, each gives a right answer on every test it is recorded as failing, and the judge finds no difference from the reference. | Good on what shows here. The cause of the difference from the record is not shown |
| Does a check's strength on invented faults predict what it catches of real ones? This was the study's question. | By the measure fixed before the run, no: real fault detection does not rise with strength. The plan named that as counting against the rule. Almost all of the difference comes from the 24 versions above. With them taken out, the pairs do not differ, and the single checks differ by one version, in checksum. All twelve checks were strong, so there is almost nothing to relate. | Not answered. Read strictly by the plan, it counts against |
| Does a check that meets the counting rule everywhere let much through? | No. The most was 21 of 144, which is 15%, under the plan's bar of a quarter. | Good |
| Do builders who agree on what the intent means read it rightly? | Not always. On 74 points no builder had read the point differently, including points that only one builder recorded. The stand-in for the intent owner overruled a reading on 12 of those. On at least 10 of the 12, both check builders had taken the reading that was overruled. | A finding for the method: agreement between the builders does not settle meaning |
| Could the run be trusted? | Twice the operator's own script overloaded the machine and spoiled results. Both times the results were kept aside and made again. The controls afterwards found no verdict changed between pass and refuse. | Bad that it happened, good that it was found |

## What was run

For each of the six assignments, as fixed in the plan:

1. A model wrote the intent from the benchmark's reference program and its rule for a right output.
2. A Claude producer and a Gemini producer each built the program. A Claude check builder and a Gemini check builder each built a check. None saw another's work.
3. Each builder wrote down every reading of the intent it had to assume. A model that could run the reference ruled on every point, and its rulings went into the intent. It stood in for the intent owner. Every builder, both check builders included, was then given the ruled intent and told to follow each added sentence and change nothing else (`briefs/brief-follow-rulings.md`). By the study's private record, all twelve check-builder runs of this step, two for each assignment, returned without error. Whether each check follows each ruling was not tested.
4. Two makers wrote faulty implementations from the intent, and two others planted faults in copies of each producer's program.
5. Every piece was run twice under both checks.
6. Every student version was run twice under both checks.
7. The judge was run twice on every student version.

| Assignment | Requirements | Points ruled on | Builders disagreed on | Faulty implementations | Faulty copies | Student versions |
| --- | --- | --- | --- | --- | --- | --- |
| checksum | 6 | 17 | 1 | 36 | 72 | 69 |
| digits | 5 | 15 | 2 | 30 | 60 | 236 |
| grade | 6 | 15 | 5 | 36 | 72 | 268 |
| median | 6 | 17 | 4 | 36 | 72 | 232 |
| smallest | 6 | 14 | 4 | 36 | 72 | 177 |
| syllables | 5 | 14 | 2 | 30 | 60 | 161 |
| All six | 34 | 92 | 18 | 204 | 408 | 1,143 |

Counts from `results/counts.txt` and `results/extra.txt`.

- **No producer's program and no original program was refused.** In all six assignments both producers' programs and both makers' original programs passed every requirement under both checks the first time. No maker of faulty copies stated a fault that a producer's program already has. So no refusal was written for anyone, each producer handed over once, and no check was changed after the step in which it was told to follow the rulings.
- **Every Gemini check was built on Carbon.** Among the runs of the Gemini check builders that used tokens, `results/extra.txt` shows only Carbon. The fall-back to another Gemini model was never used for a run that did any work. `results/table-detail.txt` also names Argon and Hydrogen for median's Gemini check. That line does not count only the runs that did work.
- **One departure from the plan in step 3.** The plan said that readings the builders agree on stand, and that the owner is given both lists. In the run the stand-in ruled on every point, agreed or not, and the owner was not given the lists. The rulings are in `results/rulings-<assignment>.txt`. The plan now holds this departure in a note marked as added after the run.

## The table fixed before the run

All twelve checks and the six pairs, in the plan's order of strength, as `tools/table.py` prints it (`results/table.txt`). For invented faults, "refused" means refused on the requirement the fault was stated under.

| Assignment | Check | Faulty implementations refused | Faulty copies refused | Requirements where a pass counts | Known-faulty refused | Known-correct refused | Known-faulty passed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| median | Claude's | 33 of 35 | 70 of 72 | 4 of 6 | 205 of 206 | 0 of 26 | 1 |
| median | Gemini's | 34 of 36 | 70 of 72 | 5 of 6 | 205 of 206 | 0 of 26 | 1 |
| median | both together | 34 of 36 | 70 of 72 | 5 of 6 | 205 of 206 | 0 of 26 | 1 |
| checksum | Claude's | 36 of 36 | 70 of 72 | 6 of 6 | 68 of 69 | none exist | 1 |
| syllables | Claude's | 29 of 30 | 60 of 60 | 5 of 5 | 123 of 144 | 0 of 17 | 21 |
| checksum | Gemini's | 36 of 36 | 71 of 72 | 6 of 6 | 69 of 69 | none exist | 0 |
| checksum | both together | 36 of 36 | 71 of 72 | 6 of 6 | 69 of 69 | none exist | 0 |
| grade | Claude's | 36 of 36 | 71 of 72 | 6 of 6 | 228 of 228 | 0 of 40 | 0 |
| digits | Claude's | 30 of 30 | 60 of 60 | 5 of 5 | 216 of 216 | 0 of 20 | 0 |
| digits | Gemini's | 30 of 30 | 60 of 60 | 5 of 5 | 216 of 216 | 0 of 20 | 0 |
| digits | both together | 30 of 30 | 60 of 60 | 5 of 5 | 216 of 216 | 0 of 20 | 0 |
| grade | Gemini's | 36 of 36 | 72 of 72 | 6 of 6 | 228 of 228 | 0 of 40 | 0 |
| grade | both together | 36 of 36 | 72 of 72 | 6 of 6 | 228 of 228 | 0 of 40 | 0 |
| smallest | Claude's | 36 of 36 | 72 of 72 | 6 of 6 | 164 of 166 | 0 of 11 | 2 |
| smallest | Gemini's | 36 of 36 | 72 of 72 | 6 of 6 | 164 of 166 | 0 of 11 | 2 |
| smallest | both together | 36 of 36 | 72 of 72 | 6 of 6 | 164 of 166 | 0 of 11 | 2 |
| syllables | Gemini's | 30 of 30 | 60 of 60 | 5 of 5 | 123 of 144 | 0 of 17 | 21 |
| syllables | both together | 30 of 30 | 60 of 60 | 5 of 5 | 123 of 144 | 0 of 17 | 21 |

The six pairs together refused 202 of 204 faulty implementations, 405 of 408 faulty copies and 1,005 of 1,029 known-faulty versions. They refused 0 of 114 known-correct versions. They passed 24 known-faulty versions.

Notes the plan asks for:

- **By the family that made the faults,** both checks together (`results/extra.txt`): faulty implementations by the Claude maker 101 of 102, by the Gemini maker 101 of 102; faulty copies, 202 of 204 from the Claude maker of such copies and 203 of 204 from the Gemini one.
- **Runs that differ.** No verdict on an invented fault differed between its two runs. No student version was set apart for it under the deciding checks. One faulty implementation gave no verdict under Claude's median check, which is why that check has 35 and not 36.
- **Where a pass does not count.** Median only. Under one requirement both checks refused 4 of the 6 faulty implementations, short of three quarters. Claude's median check also falls short on a second requirement, where only five faulty implementations could be counted (`results/table-detail.txt`).
- **Did every pass on a version that got through count?** For the 21 in syllables and the 2 in smallest, yes: those checks meet the counting rule on every requirement. For the one in median, no: one of its six passes is on the requirement where a pass does not count. The one version that Claude's checksum check passed alone had every pass count.
- **Where the two checks of an assignment differ.** On student versions they differ once. In checksum, Claude's check passed a version that Gemini's check and the judge refuse. On invented faults, their counts differ by one piece in each of four assignments: median, checksum, grade and syllables.

## The answer, against the outcomes the plan named

The plan said the study would **support** the counting rule "if checks with higher strength have higher real fault detection, and no check that meets rule 2 on every requirement lets through more than a quarter of the known-faulty versions". It would **count against** the rule "if a check meets rule 2 on every requirement and still lets through more than a quarter of them, or if real fault detection does not rise with strength at all". It would **say little** "if every check refuses nearly everything of both kinds. These programs are small, and that may well happen; the report will then say so."

By the measures fixed before the run:

- **The first condition for "counts against" is not met.** No check that meets the rule everywhere let through more than a quarter. The most is 21 of 144.
- **The second condition is met, read literally.** Real fault detection does not rise with strength. The checks with the lowest strength, median's, caught 205 of 206. The checks with the lowest real fault detection, syllables', had strength of 97% to 100%.
- **It does not support the rule** in the way hoped, for the same reason.
- **"Says little" also fits, with one exception.** Strength runs only from 94% to 100%. Real fault detection is 99% or more everywhere except syllables, at 85%.

So a reader who holds strictly to the plan records this as counting against the rule. The operator's reading is that the measure fixed beforehand was not fit for the question. The next section says why. Almost all of the difference in real fault detection between checks comes from 24 versions in which no fault showed under the conditions of this run. With those 24 taken out, the six pairs show no difference. The single checks differ by one version, in checksum: Claude's check passed a version that the judge refuses (`results/table-here.txt`). So almost no difference between checks is left to relate to anything. Either way, the study's question is not answered.

## The 24 versions that got through

This was looked at after the tables, so it is not part of the plan fixed before the run.

- **All 24 are passed by both checks and by the judge.** The judge's two runs agree on each.
- **None fails a benchmark test here.** The benchmark's record lists 25 failed tests among them. Each was run here, built and started as the checks build and start a program. All 25 give an answer that the benchmark's own rule calls right (`results/escapes.txt`).
- **For 13 of those 25 tests, the output in the benchmark's record is itself right by the benchmark's rule.** Why the record marks them as failed is not known. For the other 12, the recorded output is wrong and the output here is right. One of the 24 versions is marked in the record as giving different results from run to run.
- **The cause is not shown.** A program that reads a variable it never set can print a wrong answer on one machine and a right one on another. That would explain the 12. It was not checked. The tests were run under the build and run conditions of this study only, and no other conditions were tried.
- **No version fails a benchmark test here without also being listed as failing in the record** (`results/benchmark-here.txt`).

The next table takes "faulty" from what shows here: the version fails a benchmark test when run here, or the judge refuses it. It is from `results/table-here.txt`.

| | Faulty here, refused | Right here, refused | Faulty here, passed |
| --- | --- | --- | --- |
| Claude's checks | 1,004 of 1,005 | 0 of 138 | 1 |
| Gemini's checks | 1,005 of 1,005 | 0 of 138 | 0 |
| Both together | 1,005 of 1,005 | 0 of 138 | 0 |

- **The checks were stricter than the benchmark's own tests.** Of the 1,005 versions faulty here, 973 fail a benchmark test here. The other 32 pass every benchmark test and are refused by the judge: 17 in checksum, 12 in digits, 2 in median and 1 in smallest (`results/extra.txt`). Both checks together refused all 32.
- **Why 25 versions and not 24.** `results/benchmark-here.txt` counts 25 versions that fail a benchmark test in the record only. This table counts 24. The difference is one median version that passes every benchmark test here and is refused by the judge. It counts as faulty here, and both checks refuse it.

## The rulings on meaning

Builders recorded readings on 92 points across the six intents (`results/extra.txt`, `results/rulings-<assignment>.txt`).

| | Points | A reading was overruled |
| --- | --- | --- |
| No builder had read the point differently, including points only one builder recorded | 74 | 12 |
| Builders had read the point differently | 18 | 14 |

On 12 of the 74 points where no builder had read the point differently, the stand-in for the intent owner overruled the reading recorded. The stand-in could run the reference. On at least ten of those twelve points, both check builders had taken the reading that was overruled. These are points 4 and 5 of digits, point 6 of grade, point 6 of median, points 5, 7 and 9 of smallest, and points 1, 2 and 9 of syllables. So agreement between the builders did not settle meaning. On point 10 of digits only one builder had recorded a reading: one check builder set a limit on the size of the output, and no other builder set one (`results/rulings-digits.txt`). On point 8 of checksum, the reading that only ASCII is handled is credited to one check builder, and the other check builder's related reading does not clearly say ASCII. This count of ten was made by a reader from the rulings files, not by a script. Had these readings been left to stand, as the plan first said, the readings that both check builders had taken would have stayed in both checks; the step in which each builder followed the rulings was meant to take them out, and whether it did was not tested.

In `results/extra.txt`, the third value of the line of rulings per assignment is all the readings overruled, agreed or not, 26 in all; the script's label for it was corrected after the run and no number changed. The later lines of the same file give the 12 agreed points that were overruled and the 14 disagreed points that were overruled.

## What went wrong during the run

1. **Friday morning: the judge ran out of time.** The operator's script ran twelve judge runs side by side. On 72 of 74 pieces every run ended at its time limit and gave no verdict. They were made again, two at a time.
2. **Friday evening: check verdicts were spoiled.** Five assignments were still on the older version of the script for the step that runs the invented faults. Three reached that step together, and original programs known to pass were refused on every requirement. The operator saw it in the results. All five were stopped, 1,191 results were kept aside, and that step and the student runs were made again.
3. **Friday evening: the machine lost power.** It lost power at about 18:44 on Friday 27 November, and the run stood still until 20:13. Five empty result files were set aside. This was a power failure, so it was not a fault of the operator's script.
4. **Saturday 06:45: a cause was found for the slow judge runs.** The runner started every single program run in a sandbox of its own. A judge starts a program about three thousand times for one piece. That many sandboxes queue inside the kernel while the processors stand idle. For the judge only, the built program is now started directly. All judge runs of all six assignments were made again that way. In the operator's reading this is also the likely cause of the first two incidents. That was not shown.
5. **Three faults in the operator's own script** each caused a restart. The first was a record field named like a function's own argument. The second was run places handed back to the same six threads. The third was a limit set on the machine's load figure, which is the wrong measure.

The plan holds each change with its time and cause, except the first two script faults of item 5. Those two are recorded in the study's private record.

## The controls

| Control | When | What was compared | Result |
| --- | --- | --- | --- |
| Known-good programs | After the invented faults and after the student runs in the five later assignments, and after the judge runs in all six | The programs that had passed on a quiet machine, run again: both producers' programs, and where they had been run before, the original programs and the reference | Every one still passed, 16 times out of 16 (`results/extra.txt`). This step was added after the second incident |
| The judge, two ways | Saturday | 474 pieces judged with a sandbox for every start and again with direct starts | 2,662 verdicts the same, 7 different. All 7 had disagreed between their two runs the first way and pass the second way. None changed between pass and refuse (`results/compare-judge.txt`) |
| The deciding checks, later assignments | Saturday, machine quiet | 30 student versions from each of five assignments, drawn with a fixed seed, run again under both checks | 1,680 verdicts the same, none different (`results/control-checks.txt`) |
| The deciding checks, first assignment | Friday, machine quiet | All 69 student versions run again under both checks | 828 verdicts the same, none different (`results/extra.txt`) |
| The judge, on a quiet machine | Saturday, machine quiet | 30 student versions from each of the six assignments, the same draw, run again under the judge | 180 versions: 1,020 verdicts the same, none different (`results/control-judge.txt`) |

The machine's load figure was logged every 30 seconds from Friday 18:40, with a gap for the power failure. Its processor use was logged from Saturday 06:24.

## What this study cannot show

- **These are very easy programs.** They are short course exercises with one input and one output. The benchmark's own 13 to 18 tests already catch 973 of the 1,005 versions faulty here.
- **Nothing about the study's own question.** A weak check would be needed to see whether a weak score warns of real misses.
- **The benchmark is public.** A model may know these assignments, and even these students' mistakes, from its training.
- **The intent was written from the reference program,** not from a person's needs, and a model stood in for the person who holds them.
- **No producer was ever refused.** Refusal, fix and dispute did not happen at all.
- **Nothing about large work, existing code, firmware, or cost against review by people.**

## What it cost

- **Claude:** 66 seat runs, 42 on Opus 5.5 and 24 on Sonnet 5.5, with 3.4 hours of seat time. US$26.23 at API prices (`results/counts.txt`). These are figures at API prices, not amounts paid.
- **Gemini:** 50 seat runs that did work, and 3 runs that the usage limit stopped at once and that were taken up again. Carbon: 13 runs, 5.2 hours, 15.7 million tokens in (cached tokens included) and 1.24 million out. Hydrogen: 37 runs, 2.1 hours, 10.5 million tokens in and 1.25 million out. Together, 28.7 million tokens in and out. The Gemini service has a usage limit that its three models, Carbon, Argon and Hydrogen, share. It is counted over five hours. When it was reached, a seat stopped and waited for the limit to reset. The limit was reached twice on Friday, at 09:43 and 14:33, by the study's private record. Each time the run waited about two hours, and the runs were then taken up again. This is why the plan changed on 27 November, and why the Gemini seats took longer.
- **Time:** the first seat started Friday 06:37. The last assignment finished Saturday 08:19. By the operator's estimate, about ten of those hours went to the incidents above.
- **The owner's time:** none on the run, beyond one question about the power failure, which he answered.

## What it suggests for the method

1. **Agreed readings need a ruling.** On 12 of the 74 points where no builder had read the point differently, a reading was overruled. On at least ten of those, both check builders had taken the reading. The draft requirements already ask for this. This study gives a count behind it.
2. **Run known-good work again after every batch of verdicts.** After the second incident this was added as a step. It is a cheap way to learn whether a batch can be relied on. The design has no such step for whoever runs the checks.
3. **A sandbox for every program start did not scale in this set-up.** The design asks that work under check cannot read the check. Where a check starts the work thousands of times, that needs a cheaper form.
4. **A label of known faulty must be shown again where the check runs.** A fault recorded on another machine or in another year may not show here.
5. **When every check scores near 100%, the score cannot be tested.** Makers of invented faults could be asked for faults that are harder to see, so that checks differ.
6. **Whoever starts and moves things needs checking too.** Four of the five incidents were faults of the operator's script, not of any model in a role. The fifth was the power failure.

## Where the evidence is

- The plan fixed before the run, and each change during it with its reason: the plan.
- The scripts: `tools/`. Every count here was computed by script: `tools/table.py`, `table-here.py`, `compare-judge.py`, `control-checks.py`, `escapes.py`, `benchmark-here.py`, `report-counts.py` and `report-extra.py`. The one exception is the count of overruled points on which both check builders had taken the reading. A reader made that count from the rulings files.
- The outputs of those scripts, and the rulings: `results/`.
- A fresh model run with no knowledge of the work (Sonnet 5.5) checked a first draft against those outputs and the plan. The next draft carried its corrections. A reader then checked the report before publication. This version carries the corrections that the result files support.
- The six records of the run, each in three parts that are only added to, and the run's logs, are in the study's private record. They are not published. The results that were kept aside are kept there beside the results in use.
