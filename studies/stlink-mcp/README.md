---
kind: record
status: current; the plan of a study that ran on 28 and 29 November 2026; its report is report.md; the question, the measures and the rules below were written and committed before any seat of this study was started; edited for publication on 29 November 2026 without changing a rule or a measure
standing: "What the stlink-mcp study is, why it follows IntroClass, how it is run, and what is fixed before it runs. Binding on any session that runs a step of it. It runs the method (then called Independent Verification) as drafted on 27 November 2026 (requirements draft, design sixth version), with the differences listed below."
---

# The stlink-mcp study, first cut: would the method have refused what was found later?

**Names.** On 30 November 2026 some of the method's words were renamed, after this study ran. The briefs, the result files and the scripts are records of what ran and keep the earlier words: wrong version (now faulty implementation), planted copy (faulty copy), planter (maker of faulty copies), maker of wrong versions (maker of faulty implementations), untold fault (undisclosed fault), starting point or base (original), countable (eligible), shown strength (strength), real catch (real fault detection), assumed reading (assumed meaning), kept check (existing check) and hand (party). The roles were renamed the same day, and the records keep their earlier names too: holder of the needs (now intent owner), person who answers for a release (release approver), party that rules on disputes (arbiter), party that checks the intent (requirements reviewer), party that takes the sample (spot-checker), checker of the record (record auditor), whoever sets the parties to work and moves files (blind relay). In this study "the starting point" keeps its plain sense: the tool's code on 4 October 2026. The faulty copies were made from it, so it is also their original.

## Why this study

The two trials ran the method on small programs written for the purpose, with faults invented by models. IntroClass added faults made by people, but in twenty-line course exercises where every check was strong. Nothing so far is about existing code of real size. Nothing has tested the method against defects that a real project found later and then fixed.

stlink-mcp is the owner's own published tool. It is a server that lets an AI agent program, run and inspect an STM32 board through ST's command-line tools. It has a history of defects found and fixed, a written list of needs, and tests of its own to compare with.

On 28 November 2026 the owner agreed to explore how the stlink-mcp project could best be used to validate the method and possibly improve it. He then agreed to the proposal below.

## The question

On 4 October 2026 the project first had a written needs file. Defects that were in the code that day were found and fixed in the five weeks after it.

**If checks had been built on 4 October by someone who never saw the code, from the needs as written that day, would they have refused the code on those defects?**

Two more things are measured as well, because the material allows it: how the checks compare with the project's own tests on the same planted faults, and what the checks say about the code as released.

## The material

- **The code:** stlink-mcp (github.com/dii/stlink-mcp, MIT licence). The starting point is commit `cf6b9cf` of 4 October 2026, the commit that adds `tests/NEEDS.md`. 48 commits follow it, to release 0.9.0 at `4082f46`.
- **The defects:** a helper's list from the project's history, changelog and red-team notes. The list itself is kept in the study's private record. By its count 108 defects were found and fixed in 57 commits. Nineteen were fixed after the starting point, in seven commits: `c6c764b`, `376081d`, `e788258`, `1374d6b`, `9df2dc9`, `8f906a6`, `c35b2f7`. The nineteen are published as `results/defects.txt`, one sentence each with the commit that fixed it. The list is a helper's reading. Each of the nineteen is checked against git in step 6 before it is used.
- **Safety:** the study runs on one workstation. It has ST's real tools installed and real debug probes attached. The code under check is never started outside a sandbox that hides both. This was tried before the plan was written: inside the sandbox the 4 October server finds no install and no probe.

## The first cut

The whole tool is too large for a first run. Most of it needs ST's debugger and a serial console. The first cut takes what can be decided with stand-ins that only replay recorded output:

- four tools that work through ST's programmer alone: `list_probes`, `board_state`, `read_memory`, `read_fault_status`;
- what any tool does with its arguments and its files before it touches a probe;
- what the server does with its settings when it starts.

**A need is in scope** if a pass or a fail can be decided from the tool's results and from what the stand-in tools were asked to do. A stand-in tool prints recorded output and writes down how it was called. A need that requires ST's debugger, its debug server, a serial console or a real board is out of scope and is listed as not covered.

## How it is run

1. **The public material is taken from the starting point by script.** Nothing else is given to any seat but a maker of faulty copies. The material is: the README, the needs file, the nine cross-cutting needs in `AGENTS.md`, the list of tools with their descriptions and parameters as the server itself reports them, the written contract for decoding fault registers, the recorded outputs of ST's tools that the project keeps, and the names of the files in a real install of ST's tools.
2. **The intent.** A seat writes it from that material, after answering the questions in `intent-questions.md`. It writes down every point the material does not settle, with a suggested answer. The owner, who holds the needs, approves the intent and answers those points. He answers from what he wants the tool to do. He says where a later fix informed his answer.
3. **The checks.** A Claude check builder and a Gemini check builder each build a check from the approved intent and the public material. A check talks to the server over its public protocol and gives it stand-in tools. Neither builder sees the code, the tests, the history, or the other's work. Each records the readings it had to assume.
4. **Readings.** A seat compares the two lists. Every point, agreed or not, goes to the owner with a suggested answer. His rulings go into the intent, and both builders follow them.
5. **Faulty work.** A Claude and a Gemini maker of faulty copies each get the intent and the source code as of the starting point. Each plants faults in copies of it and states any fault the code already has. There are no faulty implementations written from the intent alone, because nobody can write this server from nothing in a study.
6. **The defects are mapped before any check is run on the code.** For each of the nineteen, the operator checks in git whether the faulty code was present at the starting point. A fresh reader is given the defect as its fix describes it, the approved intent and the needs file, and never a check. The reader says whether the defect is in scope, which requirement of the intent it breaks if any, and whether the needs file of 4 October already stated the need.
7. **The runs.** Each check is run twice on: the code at the starting point; the code just before and just after each of the seven fix commits; the release; and every faulty copy. The project's own tests, as they stood at the starting point, are run on every faulty copy as a baseline.
8. **Stated faults.** If a maker of faulty copies states a fault that the code already has, that fault goes to both check builders in the intent's words. What the checks refuse after that is reported apart from what they refused as first built.

Models: Opus 5.5 for the intent, the Claude check builder, the Claude maker of faulty copies and the fresh readers; Gemini 4 Carbon for the Gemini check builder; Gemini 4 Hydrogen for the Gemini maker of faulty copies. Every seat runs behind the fence.

**Changed during the run, 28 November, 10:50.** The intent's author returned 26 requirements and 36 points that the public material does not settle. About half are questions of meaning, which go to the owner as planned. The other half are names and forms that only the code holds: what the fields of a result are called, which arguments the server passes to the vendor's programmer, which files make an install complete, and where register description files are looked for. No builder can build a check without them, and they are not the owner's to rule on. So one step is added between steps 2 and 3. A seat that sees the source code as of the starting point writes an interface reference that answers those points and nothing else. Its brief forbids it to say what the server does with bad input, with a missing file or setting, or when a vendor tool fails. Those are the questions of meaning, and several of the later-fixed defects lie there. The operator reads the reference before it is given to anyone, and takes out anything that says more. This is a path from the code to the check builders, kept to forms. The report says so.

**Added during the run, 28 November, 12:40, before any check has been run on the code and before the owner has seen the builders' points.** The checks are also kept as they were built before the owner's rulings on the builders' readings. Those two are run on the same code beside the checks that follow the rulings. The reason: the owner rules on those points knowing the later fixes, and this shows what his rulings changed in what the checks refuse. The measures above are counted on the checks that follow the rulings, as planned. The earlier checks' results are reported apart and decide nothing. No result of either is told to the owner before he has ruled.

**Step 8 made exact, same time.** The Claude maker of faulty copies returned a list of faults it says the code of the starting point already has. The operator reads that list for the report and sends none of it on. A seat that sees the intent and that list, and no source code, restates each fault in the intent's words. That text goes to both builders only after the runs of the checks as first built are complete.

**Added during the run, 28 November, 16:25.** The owner read the builders' 34 points and found the page cryptic, because it used the intent's codes without their meaning. He asked which of the suggested answers should be challenged. The operator had by then run the checks as built before the rulings and seen their results, so it gave no view. A fresh reader answered in plain words. It saw the intent, the needs files and the points, and no code, no check and no result. Its brief and its answer are in the study's private record, and its answer is published as `results/points-first-reader.txt`. This is a second opinion on the suggested answers before the owner rules. The plan did not have one.

**Added during the run, 28 November, 18:50.** After the rulings, the Gemini-built check gives a verdict on T5 (calls go through ST's server only while it runs) that does not repeat. It refused in one run and did not check in the other. The operator read the messages without opening the check. Its reading is this. The check itself listens on port 7184 to make the case where ST's server runs. The server under check runs in a sandbox with its own network and cannot see that listener. Two runs side by side cannot both hold the port. By rule 1 the verdict is not used. To test that reading, that check is run alone on the starting point after the main runs, twice, with nothing else running. The reading holds if the check then refuses T5 both times for the same reason. The owner asked whether the runs should take turns instead. The batch is not made again in turns, because no count would change. The owner agreed. For later studies: every run gets its own private network, so that runs side by side cannot collide.

**Entered after the fact, 29 November.** Three things were done on 28 November and not entered here at the time. They are in the study's private record of that day and in the report's list of departures. (1) At 18:12 the main job was stopped and the control after a batch (rule 8) was changed. It now compares the starting point's verdicts requirement by requirement and leaves out a verdict that did not repeat in either run. (2) After the first fresh reader, a second reader on Gemini 4 Carbon was asked, at the owner's request, which answer is right on the challenged points. It saw the first reader's answer. The operator, who had seen results, then checked three outside facts on the web and gave the owner one recommendation on 15 points. He accepted it. (3) The checks as built were run on the code at the 16 commits only, not on the faulty copies.

**Entered after the fact, 30 November.** The refusals outside the mapped defects were judged by two fresh readers against the intent as it stood, instead of by the owner, whom the plan's measure of wrong refusals names. The owner was asked on 30 November, and his answers said what the tool should do from then on, which is a change to its intent. The readers' brief, input and answers are in `results/refusal-judgement/`, and the report's incident 9 says why.

## The measures, fixed before the run

- **Real fault detection.** Of the later-fixed defects that were present at the starting point and are in scope: how many each check, and the two together, refuse on the code at the starting point, on the requirement the defect was mapped to. Each defect is reported by name, in one of three groups: the need was written on 4 October; the need was not written but was raised by the method's own steps (the intent author's questions, a builder's reading, a statement by a maker of faulty copies) and ruled on; the need was never raised.
- **Does the refusal follow the fix?** For each defect a check refuses: whether the same requirement passes on the code just after the fix.
- **Strength.** By requirement, the share of faulty copies each check refuses on the requirement the fault was stated under. It is counted only where the check passes the starting point on that requirement.
- **The project's own tests on the same faulty copies:** the share that make at least one test fail.
- **Wrong refusals.** Every requirement on which a check refuses the starting point or the release, and which is not one of the mapped defects, is put to the owner as either a real defect or a wrong refusal.
- **Cost:** seat runs, and the owner's minutes.

Nineteen defects, of which only some will be in scope, is a small number. This is a set of cases, each reported by name. No rate from it may be quoted without the count behind it.

**What would count as what.** It supports the method if the checks together refuse at least half of the in-scope defects whose need was written on 4 October, and those refusals go away at the fix. It counts against the method if they refuse fewer than a quarter of them, or if more of the checks' refusals of the starting point are wrong than right. Anything between says little.

## Rules fixed before the run

1. **A verdict repeats or it is not used.** Every run is made twice.
2. **When a pass counts.** On a requirement, when the checks together have refused at least three quarters of the eligible faulty copies stated under it, with at least six.
3. **A refusal of a faulty copy counts only where the same check passes the starting point** on that requirement.
4. **No round of improvement,** apart from step 8.
5. **No seat but a maker of faulty copies sees the source code. No seat sees the tests, the git history, the changelog, the red-team notes or the list of defects,** apart from the fresh reader of step 6, who sees the nineteen defects as described and never a check.
6. **The release's behaviour is never used to rule on what was meant.** It was written after the defects were found.
7. **The operator is fenced as before.** Stages are started by script. What a seat is sent from another side is written by a seat. The operator does not open a check. While planning, the operator has read the project's README, its needs file, the head of one test file and the names of its recorded outputs. None of that reaches a seat except as the public material of step 1. Any change to this plan during the run is entered here, with its reason, before it is made.
8. **After every batch of runs the starting point is run again.** The batch is not used if a verdict on it has changed.
9. **The stop.** If the measures are not complete by the evening of Tuesday 1 December 2026, what exists is reported as it stands.

## Where this run differs from the design's sixth version

- **Existing code, no producer.** The work is code that already exists. Nothing is handed over, refused, fixed and handed over again. The design does not yet cover existing code.
- **One kind of faulty work.** Faulty copies only, from two kinds of maker.
- **The checks cannot be tried against anything real while they are built,** as the method intends. Here the check also has to stand in for ST's tools. How well a builder can do that from recorded output alone is part of what this cut finds out.

## What this study cannot show

- A handful of defects from one project by one author.
- The owner holds the needs and also wrote the code and fixed the defects. His answers on what was meant are given with that knowledge.
- The first cut leaves out everything that needs the debugger or a board, which is where most of the tool's hard behaviour is.
- The models may know this public repository, including its later versions.
