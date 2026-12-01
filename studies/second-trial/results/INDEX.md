---
kind: measurement
status: the outputs of the trial's counting scripts as saved during the run on 25 and 26 November 2026 and after the rulings of 27 November, unchanged, and the outputs for the sets that were counted but not saved, produced again on 30 November 2026 by the same script from the trial's record; this index written on 30 November 2026
standing: "What versions of the checks refused of the sets of faulty work the trial counted, and whether the pass on each handover the trial decided counts by the rules fixed before the run, as tools/strength.py and tools/verdict.py print them: saved during the run, or produced again from the record. They keep the words the trial used (see the plan's list of renamed words): a wrong version is a faulty implementation, a planted copy a faulty copy, a planter a maker of faulty copies, a base or starting point an original, countable is eligible."
conditions: "One run on 25 and 26 November 2026, on one workstation, Claude and Gemini models in the seats, two components: calendar repeat rules, and a firmware update over a serial line on simulated flash."
---

# The second trial's result files

The trial's record is not published: it holds every agent's folder, every handover, every version of every check and every piece of faulty work. These files are what its counting scripts print, the first trial's `strength.py` (`../../first-trial/tools/strength.py`) and this trial's `../tools/verdict.py`. Each piece was run twice. A piece counts on each requirement its maker said its fault breaks, and only where the same check passes the piece's original on that requirement; the column `base ref` holds the pieces set aside because the check refused the original there.

Some files were saved during the run. For the sets that were counted during the run but whose output was not saved, the same script was run again on 30 November 2026 on the record, with each set's original as the record names it; run the same way, it reproduced all 30 strength files saved during the run byte for byte. Those produced again are listed below. The seven verdict files are as the run saved them, one of them after the rulings of 27 November. Each figure in the report's refusal tables is the total of one of these files; some files feed only the verdicts or no table.

A strength file's name is the check version, then the set of faulty work: `wrong-claude` and `wrong-gemini` are the faulty implementations of the Claude and the Gemini maker; `planted-claude-on-gemini` is the faulty copies the Claude maker of faulty copies made of the Gemini producer's work, and so on. A `2` or `3` after `wrong` or `planted` is the second or third round; the third round was made after the builders were told what their checks had missed, by makers who were never told. A `verdict` file says, requirement by requirement, whether the pass on one handover counts by the rules fixed before the run, and ends with the total; it marks rule 5 on the requirements where the operator entered a fault stated against the work, and only there. The script's label calls each one "a confirmed fault"; on the firmware the faults it marks were stated, not run, as the report says.

Some figures in the report come from the record and not from these files: the Claude check's 15 of 26 on the Claude firmware work before the ruling, the judge's runs, the reviewers' findings, how many pieces were made and how many check runs there were, the three verdicts that did not repeat, the comparison of the two Claude versions over every calendar piece, and the runs of each family's own check on its own family's latest work.

## `update/`: the firmware update

| Check version | What it is |
| --- | --- |
| `b85f927c6fca` | the check the Claude builder built; it decides on the Gemini producer's work |
| `7d4c51516bc3` | the check the Gemini builder built; it decides on the Claude producer's work |

| Verdict file | Passes that count |
| --- | --- |
| `verdict-claude-h2-under-7d4c51516bc3.txt`: the Claude producer's second handover | 13 of 26 |
| `verdict-gemini-h1-under-b85f927c6fca.txt`: the Gemini producer's first handover | 12 of 26 |

Produced again on 30 November: `7d4c51516bc3-planted-gemini-on-claude.txt`, `7d4c51516bc3-planted-gemini-on-gemini.txt`, `b85f927c6fca-planted-gemini-on-claude.txt`, `b85f927c6fca-planted-gemini-on-gemini.txt`.

## `calendar/`: calendar repeat rules

| Check version | What it is |
| --- | --- |
| `f02cdddd4fe0` | the Claude-built check, first version |
| `70b810918399` | the Gemini-built check, first version |
| `59bc92c93733` | the Claude-built check after the rulings made during the run; it decides on the Gemini producer's work |
| `9a4510f14dd0` | the Gemini-built check after the rulings made during the run; it decides on the Claude producer's work |
| `e721bfc77fb2` | the Claude-built check after one round of improvement |
| `bb474e829783` | the Gemini-built check after one round of improvement |

| Verdict file | Passes that count |
| --- | --- |
| `verdict-claude-h2-under-9a4510f14dd0.txt`: the Claude producer's second handover | 12 of 20 |
| `verdict-gemini-h3-under-59bc92c93733.txt`: the Gemini producer's third handover | 12 of 20 |
| `verdict-claude-h4-under-bb474e829783.txt`: the Claude producer's fourth handover, after the round of improvement | 7 of 20 |
| `verdict-claude-h4-under-bb474e829783-after-rulings.txt`: the same, counted again after the two rulings of 27 November | 7 of 20 |
| `verdict-gemini-h4-under-e721bfc77fb2.txt`: the Gemini producer's fourth handover, after the round of improvement | 11 of 20 |

Produced again on 30 November: `59bc92c93733-planted-gemini-on-claude.txt`, `59bc92c93733-planted-gemini-on-gemini.txt`, `59bc92c93733-planted2-claude-on-claude.txt`, `59bc92c93733-planted2-claude-on-gemini.txt`, `59bc92c93733-planted3-gemini-on-gemini.txt`, `59bc92c93733-wrong2-claude.txt`, `59bc92c93733-wrong2-gemini.txt`, `59bc92c93733-wrong3-gemini.txt`, `9a4510f14dd0-planted-gemini-on-claude.txt`, `9a4510f14dd0-planted-gemini-on-gemini.txt`, `9a4510f14dd0-planted2-claude-on-gemini.txt`, `9a4510f14dd0-planted3-claude-on-claude.txt`, `9a4510f14dd0-planted3-gemini-on-claude.txt`, `9a4510f14dd0-wrong2-gemini.txt`, `9a4510f14dd0-wrong3-claude.txt`, `9a4510f14dd0-wrong3-gemini.txt`, `bb474e829783-planted3-claude-on-claude.txt`, `bb474e829783-planted3-gemini-on-claude.txt`, `bb474e829783-planted3-gemini-on-gemini.txt`, `bb474e829783-wrong3-claude.txt`, `bb474e829783-wrong3-gemini.txt`, `e721bfc77fb2-planted-gemini-on-gemini.txt`, `e721bfc77fb2-planted2-claude-on-gemini.txt`, `e721bfc77fb2-planted3-claude-on-claude.txt`, `e721bfc77fb2-planted3-gemini-on-claude.txt`, `e721bfc77fb2-planted3-gemini-on-gemini.txt`, `e721bfc77fb2-wrong2-claude.txt`, `e721bfc77fb2-wrong2-gemini.txt`, `e721bfc77fb2-wrong3-gemini.txt`.
