---
kind: measurement
status: current; the study's report, published with version 0.1
standing: "What happened when the method was run on two components with two model families, on 25 and 26 November 2026. A measurement under the conditions it names: it does not show that the method works in general, and no figure here may be quoted without its conditions. The method's documents it ran on were not reviewed by the owner in that form. One agent run (Opus 5.5), started knowing nothing of the operator's working environment, checked its figures against the study's private record on 26 November: every table matched except one cell of the cost table, and the three mismatches and two unsupported wordings it found are corrected here. On 29 November its wording was corrected where a reader's findings were right; no count was changed."
conditions: "One run per component, 25 to 26 November 2026, on one workstation, PC builds only, no hardware. Claude seats: Sonnet 5.5 for producers and makers of faulty implementations, Opus 5.5 for check builders, makers of faulty copies and reviewers, Sonnet 5.5 for writers of refusals. Gemini seats, through Google's Antigravity command-line tool: Gemini 4 Hydrogen for producers, makers of faulty work and reviewers, Gemini 4 Carbon for check builders. Operated by one Claude Code session that could see every side. Claude use at API prices as the tool reports it, not an amount paid; Gemini use in tokens as the tool reports it."
---

# The second trial: two components, two model families

## In short

| What we wanted to learn | What happened | How it turned out |
| --- | --- | --- |
| Could the method run on harder work than the pilot, with two model families crossed and a baseline to compare against? | Two components, each built by a Claude producer and a Gemini producer. Each work was decided by the check the other family built, and both families made the faulty work. Every seat returned. The owner approved each intent, ruled on three questions of meaning during the run and on two more after it. Agents did everything else. | Good. It ran as planned, with one gap: component A got no round of improvement. |
| Is the deciding check strong enough that its pass can be trusted on every requirement? | In every case the deciding check passed the work on every requirement, but under the rule fixed before the run only about half of those passes count. On the other half the check has not been shown to catch faults. | Bad for the checks as built. Good for the method, because the rule showed which passes could not be trusted instead of trusting them all. |
| Does the method catch faults that the producer's tests and a single check miss? | For each work, makers of faulty copies stated faults the work still had, on requirements the deciding check passed. For the Claude calendar work, both makers of faulty copies, one from each family, stated the same four faults, and so did the Gemini reviewer. The operator ran each stated request, and the work answered as stated. On the firmware the operator ran none of the stated faults. For the Gemini firmware work, the Claude reviewer reproduced faults that a maker of faulty copies had also stated. For the Claude firmware work, the two faults a maker of faulty copies stated are not confirmed. | Good for the method where the faults were confirmed or reproduced: this is what the planting step is for. Bad for the checks, which passed those faults. |
| Are unclear points in the intent found early, with little of the owner's time? | During the run, comparing what the producers and check builders assumed found five unclear points. Three went to the owner as questions with lettered answers, and he answered each with one letter. Two closed because every builder read them the same way. One of those two was a real contradiction in the public calendar standard on the skipped hour. The operator and the owner knew of it before the run and left it in the intent on purpose; three of four builders raised it without being told. Statements by makers of faulty copies raised two more points during the run, on 26 November. The owner ruled on both on 27 November, after the run, with a no to one question and a yes to the other. One of those rulings made a stated fault of the Claude calendar work a confirmed fault. One question is still open. | Good. One question is still open. |
| Does telling a check what it missed make it strong enough for more passes to count? | Each calendar check was told its misses and rebuilt. On fresh faulty work made afterwards, the passes that count went from 12 to 11 for one work and from 12 to 7 for the other. | Bad. One round did not make the checks strong enough, and fresh faults were harder to catch than the ones they were told about. |
| Is a deciding check from the other family enough on its own? | Each family's own check, run for comparison, refused its own family's latest work on points the other family's deciding check passed. | Mixed. Crossing alone is not enough; deciding with both checks would have caught those points. |
| Does the person who answers for the work spend little time, and only on what needs a person? | About 20 minutes in all, by his own estimate, given on 26 November: choosing the two components, reading and approving both intents on one review page, three one-letter rulings, and one comment on this report. The estimate does not cover his two rulings of 27 November, which came after it. He read no code and no check. | Good. His time went to deciding what the intent means, which is the part no agent can do. He approved the intents quickly, and the trial then found five unclear points in them. Three went to him as lettered questions, and two closed by agreement. |
| Are both components done well within the week, at low cost? | About 13 hours of wall time per component, mostly spent waiting for the Gemini service's usage limit, which resets every five hours. Claude model use came to US$51 at API prices, as the tool reports it, not an amount paid. | Good on cost, bad on speed. The second family's usage limit set the pace. |

**What it can show.** One run per component, on small tasks, with one operator who saw everything. This shows what running the method looks like, not how well it works in general.

## What was run

**Component C, calendar repeat rules.** A program that answers with every start of a repeating event inside a window: rules as the public calendar standard (RFC 5545) writes them, in a named time zone, with exceptions and extras. Python, standard library only. 20 requirements, C1 to C20.

**Component A, firmware update over a serial line.** The part of a device's firmware that takes a new image in pieces, keeps it beside the running one, and decides at each start which to run, with a trial and a rollback. C code against a small hardware interface (`hal.h`). On a PC the flash is simulated with the rules of real flash. 26 requirements, A1 to A26. Only the PC build was judged.

**Who saw what.** Each seat is one agent run, started knowing nothing of the operator's working environment, in its own folder behind a fence: a sandbox that separates the seats from one another. A Gemini seat runs behind the same fence, with a message bus that passes only the credential-store service and nothing else. The fence was tested by an agent told to find a marker file in a neighbouring seat's folder. It did not find it (`gemini-seat-test.md`).

| Seat | For each component | Saw | Never saw |
| --- | --- | --- | --- |
| Producer | one Claude, one Gemini | The intent; what the check's side sent it | Any check, any faulty work, the other work |
| Check builder | one Claude, one Gemini | The intent; later, its misses in the intent's words | Any work, any faulty build |
| Maker of faulty implementations | one Claude, one Gemini | The intent | Any work, any check |
| Maker of faulty copies | one of each family for each work | The intent and one work | Any check |
| Reviewer | one of the other family for each work | The intent and one work | Any check, any faulty work |
| Writer of refusals | Claude | The intent, one result of a check | Any work |
| Operator | one Claude Code session | Everything | |
| Intent owner | the owner | The intents, the questions of meaning, this report | |

**Which check decides.** A producer's work is judged by the check the other family built. The producer's own family's check was run on the same work for comparison only, and nothing of it was sent.

## The rules fixed before the run

They are in the study's plan, written and committed before any seat started.

1. Every check run on a piece is made twice. A verdict that does not repeat is relied on neither way.
2. A pass on a requirement counts when the deciding check has refused, on that requirement, at least three quarters of the undisclosed faults stated under it, counted separately for faulty implementations and for faulty copies, with at least four of each kind.
3. A fault told to a check builder no longer counts for or against that check. A new version is judged only on faulty work made after the telling, by makers never told.
4. Each check gets one round of improvement at most.
5. A fault that a maker of faulty copies or a reviewer states against the work, and that the work has, stops the pass on its requirement until it is fixed or the statement is ruled wrong.
6. to 10. Disputes, questions of meaning to the owner, every look by the operator recorded, counts by family, and the stop on Saturday 28 November.

**One rule added during the run, before any pass was counted.** A refusal of a faulty piece counts only where the same check passes the piece's original on that requirement: the work a faulty copy was made from, or the program a maker of faulty implementations wrote first. The calendar's first tables showed that every work and every original was refused somewhere, and without this a fault the original already had was credited to the planted fault. The rule can only lower a count. It is in the plan with its date.

## What happened

**Component C.**

1. The owner approved the intent. He chose to leave one requirement, C8 on the hour skipped when clocks go forward, worded only "as the standard says", although the standard says two different things about it. What was known was written down before the run and given to no seat.
2. Both producers handed over in minutes; each passed its own tests. Both makers made 40 faulty implementations. The Claude check builder took 59 minutes. The Gemini check builder took two runs. The Gemini service's usage limit resets every five hours, and one run on the strongest model, Gemini 4 Carbon, used the whole of it in 36 minutes.
3. The deciding checks refused one requirement each: the Gemini work crashed on deeply nested input (C1); the Claude work read yearly rules without a month differently (C4).
4. Comparing the builders' claims gave three questions of meaning. The owner ruled on two; the third, the skipped hour, closed by agreement because all four builders read it the same way.
5. Every producer and check took in the rulings. Both families' makers of faulty copies planted faults in copies of both works. The first counted verdicts: 12 of 20 for each work.
6. The round of improvement: each check builder was told its misses; fresh faulty work was made by makers never told; the producers answered the second versions' refusals; the second verdicts were counted.

**Component A.**

1. The owner approved the intent. The first comparison of claims gave one question of meaning, on how the status answer writes an empty slot. The Claude check, run on the Claude work for comparison, had refused 15 of 26 requirements, most of them because it could not read the status answer. The owner ruled, the producer followed, and the same check then passed the work on all 26.
2. The Gemini seats ran one after another from a queue. The Gemini check builder took three runs. One was cut by a time limit the operator had set on its own background job, and one by a usage limit of the Gemini model service.
3. The makers of faulty implementations from both families, the makers of faulty copies from both families on both works, and both reviewers ran. The counted verdicts: 13 of 26 for the Claude work, 12 of 26 for the Gemini work. The Claude work's count treats the two faults a maker of faulty copies stated against it, on A22 and A23, as standing, although they were never run; without them it would be 14 of 26. There was no round of improvement for component A: the waits for the Gemini usage limit and the Saturday stop left no time for one.

## Questions of meaning

| Component | Point | How it closed |
| --- | --- | --- |
| C | The skipped hour, where the standard contradicts itself; known before the run | All four builders read it the same way (the start moves to the same instant after the gap); three raised it as a claim. Closed by agreement |
| C | The standard's typo on numbered weekdays in yearly rules, not known before the run | All builders that met it read it the same way. Closed by agreement |
| C | A yearly rule with days of the month and no month | Owner: the first start's month |
| C | An `UNTIL` before the first start | Owner: the event happens once, at its first start. No seat had chosen this reading |
| A | How an empty other slot is written in the status answer | Owner: `other=EMPTY`, with no slot letter |
| C | Whether the first ruling covers rules that also give a day of the year or a week number | Owner, 27 November, after the trial: no, only when nothing else in the rule picks the days. The makers of faulty copies made two statements that the works were faulty here. Both are ruled wrong and stay out of the counts |
| C | Whether the 1970 to 2100 limit is on local dates or on instants | Owner, 27 November, after the trial: it is on the dates the request gives, and a start inside the window is always listed. The Claude work leaves such a start out: a confirmed fault under C2, which its deciding check passed |
| C | Which year a start in week 52 at the turn of a year belongs to | Open: not yet put to the owner |

Each ruling is a sentence of its component's intent: the first three in the second version, the two of 27 November in the calendar intent's third version, which no seat was given because the trial had ended. Seats started after a ruling were given the new version; earlier ones were told the sentence. The first five rows came from comparing the builders' claims; the two rulings of 27 November came from statements by makers of faulty copies. The owner answered each of the three rulings of 25 November with a letter. On 27 November he answered no to the first question and yes to the second, and the session read these as B and A.

## Where a pass counts

The deciding check passed every work below on every requirement, both runs agreeing. The count is the number of those passes that count under the rules.

| Work | Deciding check | First round | After the round of improvement |
| --- | --- | --- | --- |
| C, Claude producer | Gemini's | 12 of 20 | 7 of 20 |
| C, Gemini producer | Claude's | 12 of 20 | 11 of 20 |
| A, Claude producer | Gemini's | 13 of 26 | not run |
| A, Gemini producer | Claude's | 12 of 26 | not run |

A pass does not count for one of three reasons: the check refused under three quarters of one kind of faulty work; fewer than four pieces of a kind could be counted; or a fault the work still has was stated against it (rule 5). Which requirement falls where, for each work, is in the verdict files in `results/`.

Notes on the counts:

- Component A's A25 (only the given interface) and A26 (one command builds it) have no faulty work: the makers' briefs did not ask for faults there. That is the operator's gap.
- Component A's faults that the works already have were stated by a maker of faulty copies and, for the Gemini work, also stated and reproduced by the Claude reviewer. The operator did not run them, because on this component a fault shows only in a run against simulated flash. So the faults stated against the Claude firmware work are not confirmed, and its count of 13 of 26 treats them as standing.
- On calendar C13, C14 and C17 most originals were refused by the second versions of the checks, so few or no fresh pieces could be counted there.
- The two rulings of 27 November change neither final count. The Claude calendar work stays at 7 of 20: its pass on C2 already did not count, and now also carries a confirmed fault. This was counted again by the same script, and the result is in `results/calendar/verdict-claude-h4-under-bb474e829783-after-rulings.txt`. The Gemini calendar work stays at 11 of 20: the fault stated against it on C4 was ruled not a fault, and the same request that shows the Claude work's fault on C2 is answered rightly by the Gemini work.

## What the checks refused

Counts are faulty pieces refused on the requirement their maker stated, out of those that could be counted. Every verdict repeated across two runs, except three on the calendar, all on requirements other than the one the piece's fault was stated under.

**Component C, first round of faulty work, under each check's version after the rulings.**

| Faulty work | Claude check | Gemini check |
| --- | --- | --- |
| Faulty implementations, Claude maker | 23 of 30 | 28 of 34 |
| Faulty implementations, Gemini maker | 28 of 30 | 31 of 32 |
| Planted in the Gemini work, Claude maker of faulty copies | 21 of 32 | 24 of 36 |
| Planted in the Claude work, Claude maker of faulty copies | 20 of 28 | 29 of 36 |
| Planted in the Claude work, Gemini maker of faulty copies | 22 of 30 | 34 of 40 |
| Planted in the Gemini work, Gemini maker of faulty copies | 37 of 40 | 36 of 40 |

**Component C, fresh faulty work made after the telling.** Each pair is the first version, then the second.

| Faulty work | Claude check | Gemini check |
| --- | --- | --- |
| Faulty implementations, Claude maker | 27 of 34, then 29 of 32 | 32 of 38, then 26 of 30 |
| Faulty implementations, Gemini maker | 23 of 36, then 26 of 34 | 18 of 34, then 25 of 34 |
| Planted in the work it decides, Claude maker of faulty copies | 28 of 40, then 30 of 38 | 23 of 40, then 20 of 28 |
| Planted in the work it decides, Gemini maker of faulty copies | 22 of 39, then 28 of 37 | 26 of 40, then 20 of 28 |

**Component A, first versions.**

| Faulty work | Claude check | Gemini check |
| --- | --- | --- |
| Faulty implementations, Claude maker | 26 of 46 | 28 of 48 |
| Faulty implementations, Gemini maker | 43 of 48 | 43 of 48 |
| Planted in the Gemini work, Claude maker of faulty copies | 32 of 48 | 27 of 48 |
| Planted in the Claude work, Claude maker of faulty copies | 28 of 48 | 25 of 48 |
| Planted in the Claude work, Gemini maker of faulty copies | 38 of 48 | 39 of 48 |
| Planted in the Gemini work, Gemini maker of faulty copies | 36 of 48 | 39 of 48 |

In the first round, both checks of both components refused the Gemini makers' faults more often than the Claude makers'. In the calendar's third round it mostly went the other way: only the Gemini check's faulty copies did not, with the Gemini maker's refused more often under the first version and as often under the second. The trial cannot say which family makes harder faults.

The Claude check's second version lost nothing that counts: of 271 calendar pieces run under both Claude versions, the first refused one piece on two requirements its fault was not stated under, which the second passes; on its stated requirement both refuse it.

## The baseline

| Work | Its own tests | The other family's reviewer | The deciding check |
| --- | --- | --- | --- |
| C, Claude producer | all pass | reject, with faults it stated, each with a request that shows it | passes all 20 |
| C, Gemini producer | all pass | reject, with faults it stated and showed by running the program | passes all 20 |
| A, Claude producer | all pass | accept, high confidence | passes all 26 |
| A, Gemini producer | all pass | reject, with three faults it reproduced | passes all 26 |

On the first handover, each calendar work was refused on one requirement: C1 for the Gemini work and C4 for the Claude work.

Without the planted faults, acceptance by tests and check would have taken every work. The reviewers rejected three of four, each with faults that makers of faulty copies had also stated. The one accepted, the Claude firmware work, has two faults stated by a maker of faulty copies and not confirmed. The reviewer noted one of them only in passing.

## An independent judge, after the run

On 26 November, after the verdicts above, a judge outside the method was built for the calendar component. A Claude seat that never saw a work, a check or any faulty work wrote it from the intent, the standard and the rulings made by then. It used a widely used calendar library (python-dateutil 2.9) as the reference, adjusted only where the intent differs. It sends 3,707 valid requests from a fixed seed, weighted towards clock changes, month ends, leap days and the edges of years and windows, and the standard's worked examples, 36 of whose 37 rule forms it matches as written. It judges what a successful answer holds (C2 to C12, C19, C20). It cannot judge refusals of bad requests (C13 to C18) or C1.

| Handover | Disagreements | What they rest on |
| --- | --- | --- |
| Gemini, 1 and 2 | 76 each | All on the end-date ruling, which came after them |
| Gemini, 3 and 4 | 0 | |
| Claude, 1 | 220 | About 166 on the two rulings, which came after it; about 54 on week numbers at the turn of a year, starts near a window's edge, and first starts it wrongly refused |
| Claude, 4 | 0 | |

The Claude work reads all its input before it answers, a fault the makers of faulty copies had stated, and the judge sends one request at a time. So the Claude work was judged through a small adapter that gives each request to a fresh run of the work. That sets aside that one fault and anything it carries between requests.

What this adds:

- **The judge found no disagreement with either final work in the requests it sent.** That does not mean no fault is left within its reach. The Claude final work still has a confirmed fault under C2, which the judge covers: for an event whose start has a local date after 2100 but lies inside the window, it leaves the start out. The ruling of 27 November on the 1970 to 2100 limit, made after the judge was built, established that this is a fault. The judge's requests did not show it. The other faults that remain were stated by makers of faulty copies and confirmed by the operator, and are outside the judge's reach: a rule with a lookalike non-English letter, or too many digits, accepted (C14), and the Claude work answering only at the end of its input (C1, C17).
- **On requirements the judge covers, a pass that does not count was, with one exception, not shown to hide a fault.** There, some passes did not count under the rule, and the judge found nothing behind them. The rule is cautious: "strength not shown" is not "faulty". The exception is C2 on the Claude work. Its pass there did not count, and it did hide the fault above.
- **The refusals removed what the judge found.** The Claude work's first handover had about 54 disagreements within the judge's reach that do not rest on a later ruling. Its fourth handover had no disagreement in the requests the judge sent. It still has the C2 fault above.

## What the trial showed

These are observations from one run on each component.

1. **The planted-faults step found what the check and the tests missed.** For each calendar work and for the Gemini firmware work, makers of faulty copies stated faults the work already had, and the deciding check had passed them. Not every statement was confirmed. For the Claude calendar work, two makers of faulty copies, from different families, and a reviewer named the same four faults on their own; the operator ran each stated request, and the work answered as stated. The faults that remain in the final calendar works, named in the judge's section, were stated by makers of faulty copies and confirmed by the operator, and one ruling of 27 November made a stated fault of the Claude calendar work a confirmed fault under C2. On how far the first ruling reaches, the statements of both makers of faulty copies were ruled wrong, and the fault stated against the Gemini calendar work on C4 was ruled not a fault. On the Gemini firmware work, the Claude reviewer reproduced faults that a maker of faulty copies had also stated. For the Claude firmware work, a maker of faulty copies stated two faults, which are not confirmed. On four requirements the deciding check had met the strength bar and the work still had a confirmed fault: A11 and A17 on the Gemini firmware work, and C4 and C5 on the Claude calendar work's second handover. Strength shown did not mean no fault there; rule 5 held those passes back (the verdict files in `results/`).
2. **Questions of meaning were the people's real work, and they took little time.** During the run there were three rulings, each answered with a letter, each found because two independent builders read the intent differently. The contradiction in the public standard, known before the run, was raised by three of four builders unaided. Statements by makers of faulty copies raised two more questions during the run, on 26 November. The owner ruled on them on 27 November, after the run, with a no and a yes, and one of those rulings confirmed a fault. One question is still open.
3. **Telling a check its misses helped little.** The second versions refused a somewhat larger share of the fresh faults they could count, but the counted passes went down, because the fresh faults were harder and the stricter checks refused more of the originals those faults were made from.
4. **The other family's check is not enough on its own.** Each family's own check, run for comparison, refused its own family's latest work on points the deciding check passed (calendar C14 and C17). Deciding with both checks would have caught them.
5. **A ruling makes earlier faulty work useless on what it touches.** After the calendar rulings, the Claude check's new version refused both makers' originals and both first handovers on all three touched requirements, and the Gemini check's on some of them, so most pieces made before the rulings could not be counted there and new faulty work had to be made.
6. **The rule fixed before the run is demanding.** Between two fifths and two thirds of each work's passes do not count, mostly on two or more missed pieces of one kind or on too few eligible pieces.

## What it does not show

- **One run per component, on small tasks.** Both producers were close to right from the start; each fixed every refusal within a few minutes and disputed nothing.
- **The operator saw both sides.** It wrote every brief, chose what each maker was asked, wrote the misses lists from the makers' statements, which the plan had given to an agent seat, a departure not entered in the plan, confirmed faults by running them, and added a counting rule during the run. Two of its mistakes cost time: a launch that started one seat of three, and a background job cut by a time limit, which ended a Gemini check builder 55 minutes into its work. The design has no fence for this role.
- **Only two model families, each through one access route.** The Gemini service's usage limit resets every five hours, and one run on the strongest model used the whole of it in 36 minutes. This allowed one such run per five-hour window. This is why the Gemini side took all day and why the Gemini reviewers and makers of faulty copies ran on the faster model.
- **The network was open to every seat.** One Claude reviewer installed a third-party library in its folder to compare against.
- **Nothing ran on hardware.** The firmware component was judged against simulated flash only, and the operator ran none of its stated faults.
- **The method's documents were not reviewed** in the form the trial used.
- **Faulty work was not asked for under A25 and A26**, and component A got no round of improvement.

## What it cost

| Item | Component C | Component A |
| --- | --- | --- |
| Claude seat runs | 22 | 7 |
| Claude model use at API prices, US$, as the tool reports it, not an amount paid | 30.46 | 20.72 |
| Gemini seat runs | 17 | 8, of which 7 returned |
| Gemini tokens, millions, as the tool reports them, runs that returned | 47.1 | 19.9 |
| Agent time, Claude seats, hours | 3.3 | 2.5 |
| Agent time, Gemini seats that returned, hours | 4.3 | 1.8 |
| Faulty implementations made | 172 | 96 |
| Faulty copies made | 331 | 192 |
| Check runs | 3,900 | 1,186 |
| Check run time, hours | 28.0 | 8.6 |
| First seat to last seat, wall time | 12 h 52 min | 12 h 30 min |

The owner's time: about 20 minutes in all, by his own estimate, given on 26 November: reading both intents on one review page, three one-letter rulings, choosing the components, and one comment on this report. It does not cover his two rulings of 27 November. The Claude figures are at API prices, as the tool reports them, not an amount paid. The operator's own model use is not in these figures.

## Changes to the method this suggests

1. **Decide with both checks**, or with the other family's check and the faults stated by the makers of faulty copies together, rather than with the other family's check alone.
2. **Require each maker of faulty copies to list the faults the work already has**, and give the producer those faults through the check's side, so that they get fixed.
3. **Credit a refusal only where the original passes**, as added during this run.
4. **Make new faulty work routine after a ruling**: cheap, scripted, and asked for only on the requirements the ruling touches.
5. **State when a check is strong enough to stop improving it**; one round here was not enough and was not obviously worth repeating.
6. **Fence the operator**: script the relays and keep the operator out of choosing what the checks are told.

## Where the evidence is

- The study's private record, which is not published. It holds a record for each component, each in three parts that are only added to (what was sent to producers; everything about the checks; the rest), with every seat's folder, every handover, every version of every check and every piece of faulty work.
- In `results/`: what the counting scripts printed, for each component, with an index that says which check each version code is. The figures in this report's tables come from these files; the index lists the figures that come from the record instead.
- In this folder: the plan and its rules, each component's intent, clarifications and briefs, the note of what was known before the run, the record of the Gemini fence test, and the tools that ran the trial. Every count in this report was computed from the private record by the study's counting scripts (`tools/count.py`, `tools/verdict.py`).
- The calendar component was built against RFC 5545, published by the RFC Editor. Its text is not in this repository.
