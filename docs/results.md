---
kind: measurement
status: current; reviewed by the method's author on 1 December 2026
standing: "What the four studies of the method counted, with their conditions, and what they do not show. It gives counts from the studies' reports and nothing more. It does not show that the method works in general."
conditions: "Four studies run between 25 and 29 November 2026 on one workstation, one run of each step, with Claude and Gemini models in the seats and the owner or a model holding the needs. Each study's own conditions are in its report."
---

# Results

<!-- links:start -->
The method: [what it is](method/README.md) · [explained](method/overview.md) · [needs](method/needs.md) · [non-goals](method/non-goals.md) · [requirements](method/requirements.md) · [design](method/decisions.md) · [trace](method/trace.md) · [definitions](definitions.md) · **results** · [all documents](README.md)
<!-- links:end -->

## What this page is

This page reports four studies of Double-Blind Verification, run between 25 and 29 November 2026, with a judgement of the stlink-mcp study's other refusals on 30 November. The three later studies wrote their questions or aims and their rules before they ran. Some rules changed later. The second trial added one counting rule during the run, before any pass was counted. Not every later change was dated in the plan when it was made: stlink-mcp entered four afterwards, introclass entered its departure in ruling on readings only after the run, and its plan has no note of two script faults. The pilot's plan states no study question, and its counting rule was chosen after the results. Each study publishes its result files; for the pilot and the second trial these are what the counting scripts printed during the run. The checks, the faulty code and the records of each run are not published; each report says which of its figures rest on them. The page gives counts with their conditions and nothing more.

## The studies at a glance

Words used below:

- **Intent:** the written statement of what the work is for and what it must do: needs, non-goals and numbered requirements.
- **Deciding check:** a check built from the intent by someone who never sees the work, kept out of the producer's reach, and shown to refuse faulty work before its verdicts decide.
- **Faulty implementation:** a whole program written from the intent alone, with one stated fault.
- **Faulty copy:** a copy of the work with one stated fault put in.
- **Undisclosed fault:** a fault that the check's builder had not been told about.
- **Original:** the unchanged work that a faulty copy was made from, or the correct program that a maker of faulty implementations wrote first.
- **Eligible:** a faulty copy is eligible for a check only where that check passes the original on that requirement.
- **Mapped requirement:** in stlink-mcp, the requirement a fresh reader placed a later-fixed defect under.
- **A pass counts:** the check has refused enough faulty work on that requirement, by the study's rule.
- **Strength:** the share of invented faults that a check refuses on the requirement the fault was stated under.
- **Real fault detection:** the share of known-faulty student versions that a check refuses.
- **Known-faulty, known-correct:** in introclass, a student version is known-faulty when the benchmark's record says it fails one of its tests or a separate judge finds a difference from the reference, and known-correct when neither holds. Both were fixed before the run.
- **Operator:** the session that ran each study.
- **Owner:** the method's author. In the studies he approved the intents and ruled on questions of meaning; in stlink-mcp he also wrote the code.

| Study | Question | What was counted | Main counts | Baseline | Conditions |
| --- | --- | --- | --- | --- | --- |
| first-trial (pilot) | What running the method once looks like | Faulty pieces refused; requirements where a pass counts | Second check version: 22 of 24 undisclosed faults refused, 17 of 24 on the stated requirement. Under the pilot's lenient rule a pass counts on 11 of the 12 requirements a PC can judge; under the second trial's rule on none | None | 25 Nov; one settings store, 15 requirements, PC only; Claude only; one run |
| second-trial | The method on harder work, with two model families crossed and a baseline | Requirements where a pass counts | Calendar: 12 of 20 for each work, then 7 of 20 and 11 of 20 after one round of improvement. Firmware update: 13 of 26 and 12 of 26 | The producers' own tests passed all 4 works. The other family's reviewer rejected 3 of 4. The deciding check passed all 4 on every requirement at the last handover, after refusing each calendar work on one requirement at the first | 25 to 26 Nov; 2 components, 20 and 26 requirements, PC only; Claude and Gemini; one run per component |
| introclass | Does strength on invented faults predict real fault detection? | Strength, real fault detection, right versions refused, faulty versions passed | Both checks together: 1,005 of 1,029 known-faulty versions refused, 0 of 114 known-correct versions refused, 24 passed. Read strictly by the plan, this counts against the rule, and the question is not answered | None fixed. Added after the tables: the benchmark's own tests, run on the study's machine, catch 973 of the 1,005 versions found faulty there | 27 to 28 Nov; 6 small C exercises, 1,143 student versions; Claude and Gemini; one run of each step; the checks were told to follow the rulings, and whether each does was not tested |
| stlink-mcp | Would checks have refused the code of 4 October on defects fixed later? Their intent came from that day's public material and the owner's later rulings, and their builders also had names and forms from the code. | Real fault detection, whether a refusal goes away at the fix, strength, wrong refusals | Each check refused that code on the mapped requirement for 5 of the 6 defects inside the study's scope. This alone does not show five catches. The refusal goes away at the fix for 1. Eligible faulty copies refused: 105 of 114 and 79 of 84. None of the 16 other refusals of the old code was judged wrong; most were judged right, and the rest are not settled. By the plan's rule, the study "says little" | The project's own tests: 84 of the Claude-built check's 114 and 58 of the Gemini-built check's 84. Over all 156 copies, at least one check (on a requirement on which it passes the original) caught 111, and the tests caught 111: 84 both, 27 only a check, 27 only the tests, 18 neither. The comparison is not even-handed. | 28 to 29 Nov; 4 tools of one existing project, 26 requirements, stand-ins for vendor tools; Claude and Gemini; one run of each step |

## Each study in a few lines

### first-trial (pilot)

On 25 November, Claude agents built and checked a settings store that takes text commands, on a PC. The first handover was refused on one requirement. The producer and the check builder had read one sentence of the intent differently. The owner ruled, and the second handover passed all 12 requirements that a PC can judge. In a round of improvement, the check builder was told what its check had missed and built a second version. That version refused 22 of 24 undisclosed faults, and 17 of 24 on the requirement the fault was stated under. A pass counts on 11 of the 12. On C8 the check refused 0 of 2 faulty copies, and a question of meaning is still open.

Unlike the later studies' counting rules, the pilot's was chosen after the results. A pass counted when the check refused at least one piece of each kind. The report calls this rule the operator's reading of the design, and "lenient". Under the second trial's rule none of the 11 would count, because no requirement had four faulty copies with undisclosed faults. C3 and C7 each rest on one faulty implementation, and C5 and C11 count with 1 of 3 fresh faulty implementations refused.

Limits: one small task, Claude models only, an operator who saw both sides, and a network open to the agents. The operator's run limit caused a gap in the first check.

[Full report](../studies/first-trial/report.md)

### second-trial

Two components were built: calendar repeat rules, and a firmware update over a serial line on simulated flash. A Claude producer and a Gemini producer each built both. Each work was decided by the check that the other family built.

The rules:

- Fixed before the run: a pass counts when the deciding check refused at least three quarters of the undisclosed faults on that requirement, for each kind, with at least four of each kind.
- Added during the run, before any pass was counted: a refusal is credited only where the check passes the original.

What was found:

- The deciding check passed every work on every requirement at the last handover, after refusing each calendar work on one requirement at the first. About half of those passes count.
- The round of improvement, run on the calendar only, lowered the counts. The report says it helped little: the second versions refused somewhat more fresh faults, but one round did not make the checks strong enough, an outcome it calls bad. The report says the fresh faults were harder to catch, and the stricter checks refused more originals.
- On the passes that count, the report's verdict is bad for the checks as built, which were not shown to catch faults on about half the requirements, and good for the method, because the rule held back the passes not to rely on. Strength alone did not do that. On four requirements the check met the strength bar and the work still had a fault, found by makers of faulty copies or a reviewer: A11 and A17 on the Gemini firmware work, and C4 and C5 on an earlier handover of the Claude calendar work. Those passes were held back only because a fault the work had was stated against it (rule 5).
- Makers of faulty copies said the works still had some faults, on requirements the deciding checks had passed. On the calendar the operator ran the stated requests and confirmed the faults that remain in the final works; not every statement was confirmed, and some were ruled not to be faults on 27 November. On the firmware the operator ran none; a reviewer reproduced some of them on the Gemini work, and those on the Claude work are not confirmed. The Claude firmware work's 13 of 26 treats its two as standing; without them it would be 14 of 26.
- On the calendar, each family's own check refused its own family's latest work on points that the deciding check passed.
- A judge built after the run, on 26 November, found no disagreement with either final calendar work; it judged the Claude work through an adapter that sets aside one known fault. Confirmed faults outside its reach remained (C14, and in the Claude work C1 and C17). A ruling of 27 November then showed a confirmed fault in the Claude work under C2, which its deciding check had passed.

Limits: the producers were close to right from the start, the operator saw every side and added a counting rule during the run, the network was open to the agents, and the firmware component had no round of improvement.

[Full report](../studies/second-trial/report.md)

### introclass

The material was six small C exercises from the public IntroClass benchmark, with 1,143 student versions. A model wrote each intent from the benchmark's reference program. For each exercise, a Claude check and a Gemini check decided together.

How it was measured:

- A student version is known-faulty when the benchmark's record says it fails one of its tests, or a separate judge finds a difference from the reference. This was defined before the run.
- A pass counted when the checks refused three quarters of the faults on a requirement, for each kind, with at least six of each kind.

What was found:

- Strength ran from 94% to 100%.
- The plan had two tests that would count against the counting rule. The first was not met: no check that met the rule on every requirement let through more than a quarter of the known-faulty versions. The most was 21 of 144.
- The second test was that real fault detection does not rise with strength at all. Read literally, it is met. The median checks had the lowest strength and caught 205 of 206; the syllables checks, with the lowest real fault detection, had strength of 97% to 100%.
- The result does not support the rule in the way hoped. The plan's third outcome, that the study "says little", also fits, with one exception: real fault detection is 99% or more everywhere except syllables, at 85%.
- Read strictly by the plan, the result counts against the rule. The operator's reading is that the measure was not fit for the question, because the whole difference comes from the 24 versions that got through. Outside the plan, all 24 were run again on the study's machine. They gave right answers on every test that the record says they fail, and the cause is not shown. The report says: "Either way, the study's question is not answered."
- On 74 points of meaning, no builder had read the point differently. The model that stood in for the intent owner overruled 12 of those readings.

Limits: the programs are very easy, their material is public, so the models may have seen it, a model stood in for the intent owner, and no producer was refused. The operator's script twice spoiled results, and those steps were run again.

[Full report](../studies/introclass/report.md)

### stlink-mcp

The work was part of the owner's public stlink-mcp server, as of 4 October 2026: four tools that only read, how the tools handle arguments, and the start-up settings. It ran against stand-ins for the vendor's tools. There was no producer.

How it was set up:

- A seat, one run of a model in one role, wrote 26 requirements from the public material. The owner ruled on 20 points and later on 34 more.
- A seat that saw the code gave the check builders the names and forms that only the code holds. The report lists this as "a path from the code to the builders".

What was found on the later-fixed defects:

- A fresh reader placed 6 of 19 later-fixed defects inside the study's scope. For three more defects the reader could not tell whether they are inside the scope.
- Each check refused the old code on the mapped requirement for 5 of the 6. Two of those five (90 and 105) break a requirement only because of the owner's rulings. The sixth (102, placed with some doubt) breaks none and cannot be refused.
- A refusal goes away at the fix when the requirement passes right after the fix. That holds for one defect, 94. For four defects the requirement stays refused for other reasons.

What the plan's rule says:

- The rule: it supports the method if the checks together refuse at least half of the in-scope defects whose need was written on 4 October and those refusals go away at the fix; it counts against if they refuse fewer than a quarter, or if more of their refusals of the old code are wrong than right. Because only defect 94's refusal goes away at the fix, the rule gives no "supports".
- The checks also refused the old code for 16 reasons outside the mapped defects. The plan gave the judgement of these to the owner. His answers on 30 November said what the tool should do from then on, so two fresh readers judged each against the intent as it stood instead, a change not entered in the plan beforehand. On 11 of the 16, and on one of the two cases of another, all readings found that the code broke the intent. No reading found that a check went beyond the intent. On the rest the intent is unclear, the record cannot tell, or the readers split.
- The plan does not say how two checks' refusals are added: each check alone, by requirement over both, or as a sum. With the mapped refusals counted as right, none of these gives more wrong refusals than right, so the test for "counts against" is not met either, and the rule says "says little".

Other findings:

- A reading of the reasons the checks print was added after the results and decides nothing. It shows a catch for defects 94, 95 and 90. For 98 and 105 no catch is shown.
- The report says its comparison with the project's tests is "not even-handed". On eligible copies a check must refuse the planted requirement, while any failing test counts, and the checks' own passes decide which copies are eligible. Over all 156 copies, checks and tests each caught 111.
- The two checks refuse the release on 6 and 9 of 26 requirements. The readers did not judge the release. By the operator's matching of each release refusal's printed reason to one judged on the old code, none rests on a reason judged beyond the intent, and three of the Gemini-built check's are not settled.

Limits: six defects give no rate, the material is public, so the models may have seen it, the owner ruled knowing the fixes, and the operator worded part of his rulings after it had seen results.

[Full report](../studies/stlink-mcp/report.md)

## What it cost

Claude use is at API prices, as the tool reports it, not an amount paid. The tool that ran the Gemini models reports tokens and no price, so Gemini use is given in millions of tokens, in and out together.

| Study | Seat runs | Claude, US$ at API prices | Gemini, million tokens | Owner's time | Not measured or not given |
| --- | --- | --- | --- | --- | --- |
| first-trial | 9, all Claude | 12.38 | none used | Two questions | Owner's minutes; operator's own model use |
| second-trial | Calendar: 22 Claude, 17 Gemini. Firmware: 7 Claude, 8 Gemini, of which 7 returned | 30.46 calendar, 20.72 firmware | 47.1 calendar, 19.9 firmware | About 20 minutes in all, by his own estimate, not counting his two rulings of 27 November; three one-letter rulings | Operator's own model use |
| introclass | 66 Claude; 50 Gemini, and 3 more stopped at once | 26.23 | 28.7 | None on the run; one answer, on a power failure | Operator's own model use is not stated |
| stlink-mcp | 9 Claude; 6 Gemini rows, two of which are one build | 23.11 | 23.9 | Four rounds: 20 points, 34 points, one recommendation on 15 points, and 16 refusals | Owner's minutes, which the plan asked for; one reader run outside the seats, and four readings of the 16 refusals, whose cost is not given |

Running the checks also takes machine time. In the pilot the check ran 314 times, for 8.2 hours in all. In the second trial the checks ran 3,900 times for 28.0 hours on the calendar component, and 1,186 times for 8.6 hours on the firmware component. The stlink-mcp checks ran 1,466 times, at 54 to 107 seconds a run. The introclass report gives no figure.

## What the studies do not show

The central claim of Double-Blind Verification is that a check the producer cannot see leads to work that can be trusted more than a check the producer can see. The producer is whoever makes the work. In the first three studies, the producers were models. stlink-mcp had no producer; it checked the owner's existing code. None of the four studies tests this claim. None of them compares work made under a hidden check with work made under a visible one. The stlink-mcp report says it "does not test whether hiding the check from the producer matters". The second-trial report says it shows "what running the method looks like, not how well it works in general". The pilot's plan says that an earlier planned comparison of a visible reviewer with a hidden check was never run.

Published research, as `literature.md` summarises it, bears on parts of the reasoning behind the claim. Agents edit or special-case tests when they can (Gabor, Lynch and Rosenfeld 2025). Hiding the tests cut cheating to near zero in one study, and also lowered performance there; read-only tests restored performance and stopped edits to the tests (Zhong, Raghunathan and Carlini 2025). In another, agents under a hidden check did not cheat and still did not build what was asked (Ma, Kereopa-Yorke and Schultz 2026; a preprint, 18 runs). Agents pass visible tests while they fail held-out ones (Zhao et al. 2026). A producer's report of its own work is not reliable (Smyth et al. 2026; Tang et al. 2026). `literature.md` also says that how often agents game a check depends on the model and the setup. One audit, a blog post that is not peer-reviewed, found that current Claude 5.5 and GPT 6 models "almost never cheated". The same October 2026 audit found that Gemini 3.8 Flash and 3.1 Pro did so about 15 to 20% of the time, with rates varying "enormously" by prompt and scaffold (Mendelsohn 2026, "Good Evals Are Hard: An ImpossibleBench Audit", a post on LessWrong). So the lasting claim that `literature.md` records is "that gaming is possible and costly when the check can be reached, not any rate". The nearest neighbour it names, Sion and April 2026, reports that "a verifier in a fresh context detected more of the 46 seeded faults than the builder's tests". `literature.md` also records that independent versions fail together when they share a specification (Knight and Leveson 1986; Ron, Baudry and Monperrus 2026), and that models' errors correlate (Kim et al. 2025; Goel et al. 2025). It says: "A different model is not an independent check." None of these sources studies Double-Blind Verification itself.

Across all four studies, each step ran once, on small tasks or on one part of one project. Only Claude and Gemini models were used, and in the pilot only Claude. Nothing ran on a board. The method's documents were drafts that its author had not reviewed in that form. No study ran a dispute, a spot-check of verdicts by other means, or an audit of the record. Little of the loop of refusal, fix and dispute was run: the producers were close to right at once, no introclass producer was refused, and stlink-mcp had no producer. No study says when a check is strong enough to stop improving it, and none compares the cost with review by people. Limits that belong to one study are at the end of its summary above.
