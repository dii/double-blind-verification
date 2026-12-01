---
kind: measurement
status: the outputs of the trial's counting script as it saved them on 25 November 2026, unchanged; this index written on 30 November 2026
standing: "What one version of the check refused of one set of faulty work, requirement by requirement, as tools/strength.py printed it during the run. The counts in the report's table of where a pass counts come from these files. They keep the words the trial used (see the plan's list of renamed words): a wrong version is a faulty implementation, a planted copy a faulty copy, a base or starting point an original."
conditions: "One run on 25 November 2026, on one workstation, Claude models in every seat, one small component: a settings store that takes text commands, on a PC."
---

# The first trial's result files

The trial's record is not published: it holds every agent's folder, both handovers, both versions of the check and all the faulty work. These files are what the counting script, `../tools/strength.py`, printed for each set of faulty work, saved as it ran. Each piece was run twice. A piece counts on each requirement its maker said its fault breaks, so a file can count more entries than pieces.

The check had two versions: `641cbdd795cd`, the first, and `d715bed1a21e`, the second, built after its builder was told what the first had missed.

| File | Version of the check | Faulty work |
| --- | --- | --- |
| `641cbdd795cd-wrong.txt` | first | the first round of faulty implementations, 27 pieces |
| `641cbdd795cd-planted.txt` | first | the first round of faulty copies, 26 pieces |
| `641cbdd795cd-wrong2.txt` | first | the second round of faulty implementations, 12 pieces, run as a baseline before the second version |
| `641cbdd795cd-planted2.txt` | first | the second round of faulty copies, 12 pieces, the same |
| `d715bed1a21e-wrong2.txt` | second | the second round of faulty implementations, none of which its builder had been told about |
| `d715bed1a21e-planted2.txt` | second | the second round of faulty copies, the same |
| `d715bed1a21e-wrong.txt` | second | the first round of faulty implementations |
| `d715bed1a21e-planted.txt` | second | the first round of faulty copies |

The report's table of where a pass counts uses the second version's files: the second round for C1, C4, C5 and C11, and the first round for the other requirements.

`record-extract.txt` holds three entries of the trial's record, unchanged: how the faulty copies were carried from the first handover to the second, and the verdict on the second handover under each version of the check, with its counts.

Some figures in the report come from the record and not from these files: the verdicts on the first handover; the first table's counts by piece and the notes on single pieces under it (a piece that breaks only C9, five pieces refused on other requirements); how many times the check ran; and how many pieces were read by hand.
