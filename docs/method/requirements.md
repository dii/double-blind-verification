---
kind: intent
status: approved
standing: "Part of the system's intent, with needs.md and non-goals.md; approved with them, after which it is not edited in place. Requirements are what is decided against, and whoever writes a check reads these three files and docs/definitions.md, never a rationale file. Until approved, a draft from which no check derives. tools/check_intent.py fails any commit that edits approved text in place."
scope: Double-Blind Verification, the method
author: Dawid Oosthuizen
started: 2026-09-14
approved_on: 2026-12-01
---

# Requirements

<!-- links:start -->
The method: [what it is](README.md) · [explained](overview.md) · [needs](needs.md) · [non-goals](non-goals.md) · **requirements** · [design](decisions.md) · [trace](trace.md) · [definitions](../definitions.md) · [results](../results.md) · [all documents](../README.md)
<!-- links:end -->

A requirement says what must be true, not how it is built and not why it matters. It is one sentence a reader can decide a pass or a fail against, numbered, with a short title, and no rationale inside the sentence. It names no role, setting or count that is one way of meeting it. Each one names the stakeholder need it serves (`needs.md`). IDs are numbered from 1 within this folder; from approval an ID is permanent, never reused or renumbered.

**These are the requirements of version 0.1, approved by the method's author on 1 December 2026. They may change in later versions.** The last independent reading of them, by readers of two model families on 25 October 2026, covered the 40 requirements of that time; the reading of those added or changed since is the first step of version 0.2.

## SN1 Trust in work no one can read in full

### R1 Trust readable from the record

For every piece of work under the method and every release, the record alone, without the work, shows which requirements a deciding check passed, each such check's strength and recorded error rate, and which requirements no deciding check decided.

Serves: [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN7](needs.md#sn7-a-record-others-can-follow)

### R2 One path to acceptance, whoever produced the work

Every piece of work takes the same path to acceptance whoever or whatever produced it.

Serves: [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full)

## SN2 Intent clear enough to judge and check

### R3 Intent written apart from the work

Every component under the method has its intent written apart from the work, each requirement stated so that someone who has not seen the work can build a deciding check from it and decide pass or fail against it.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN7](needs.md#sn7-a-record-others-can-follow)

### R4 Intent approved before any verdict counts

No verdict counts toward acceptance unless it was given against a version of the intent that whoever holds its needs has approved as what they want.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN7](needs.md#sn7-a-record-others-can-follow)

### R5 A person holds the system's needs

Whoever holds the needs of the system as a whole is a person, named in the record.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it), [SN7](needs.md#sn7-a-record-others-can-follow)

### R6 Intent checked before it is approved

Before a version of the intent is approved, it has been checked for being coherent, complete and conclusive enough to build deciding checks and the work from, and the result is recorded with the approval.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN7](needs.md#sn7-a-record-others-can-follow)

### R7 A claim that intent cannot be built from

Anyone who reads the intent to build a deciding check or the work from it may record that they cannot build from a part of it; that claim by itself does not make the part unclear.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check)

### R8 Closing a claim that intent cannot be built from

A claim that a part of the intent cannot be built from is closed either by someone else building from that part, or by a ruling from whoever holds the need that the part is unclear.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it)

### R9 A part ruled unclear passes nothing

A part of the intent ruled unclear is marked, and nothing is recorded as passing it until whoever holds the need has revised it.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R10 Claims about the intent kept in the record

Every claim that a part of the intent cannot be built from, how it closed and who ruled on it are in the record.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN7](needs.md#sn7-a-record-others-can-follow)

### R60 Assumed meanings recorded

Anyone who builds a deciding check or the work from the intent records each point where they had to assume what the intent means.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN7](needs.md#sn7-a-record-others-can-follow)

### R61 An assumed meaning needs a ruling, unless allowed

A verdict that rests on an assumed meaning nobody has ruled on does not count toward acceptance, unless the organisation's written rule for the cost of a wrong pass allows that meaning.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R66 A ruling where assumed meanings differ

When the record shows different assumed meanings of the same part of the intent, a verdict that rests on any of them counts toward acceptance only after a ruling on that part.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R62 A ruling on meaning written into the intent

Every ruling on what the intent means is written into the intent.

Serves: [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN9](needs.md#sn9-verdicts-follow-the-intent)

## SN3 A pass they can rely on

### R11 The deciding check out of the producer's reach

No producer ever reads, changes, selects or influences the content of a deciding check that judges its work, except by showing that one of the check's verdicts was wrong, or through faulty work made from a copy of its work.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R12 The deciding check built from the intent

Every deciding check is built from the intent, and from nothing of the work it judges except the check's recorded wrong verdicts and what they show.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R13 Who built each deciding check, and from what

The record shows who or what built each version of every deciding check and what they were given.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN7](needs.md#sn7-a-record-others-can-follow)

### R14 The released version, where it runs

Every verdict a release relies on was given on the exact version released, run where that version is released to run or with every difference from there recorded as not covered, and the record names the version and the environment.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN7](needs.md#sn7-a-record-others-can-follow)

### R15 Verdicts others can re-run

For any recorded verdict, anyone other than whoever ran it, an outsider included, can re-run the recorded check version on the recorded work version where it ran.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN7](needs.md#sn7-a-record-others-can-follow)

### R16 A verdict that does not repeat

A verdict that does not come out the same when the same check is run again on the same work is recorded as not repeating.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R44 A verdict that does not repeat is not relied on

No verdict that does not repeat is relied on as a pass or as a refusal.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R49 Faulty work not chosen by the producer

The record shows that no producer whose work a deciding check judges chose the faults in the faulty work that shows that check's strength.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R51 Work that does not repeat fails

Where the record shows the cause lies in the work, the work fails each requirement on which the verdict did not repeat.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from)

### R52 Undecided until the cause is shown

Until the record shows whether the cause lies in the check or in the work, each requirement on which the verdict did not repeat is undecided for that version of the work.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R57 Faults kept from the producer

No producer whose work a deciding check judges is told or shown the faults in the faulty work that shows that check's strength.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R59 A fault shown by running the work

No version of the work passes a requirement while a run of that version, one that repeats, shows it failing that requirement.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from)

### R63 Every deciding check must pass

Where more than one deciding check decides a requirement for a version of the work, that version passes the requirement only if each of them passes it.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

## SN4 Checks of known and proportionate strength

### R17 Strength shown by faults refused

For every check on a component under the method, the record states its strength as the faults it has been shown to refuse in faulty work, not as what it covers, and shows a check without such evidence as of unknown strength.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full)

### R18 Strength shown for each requirement before it is decided

No version of a deciding check decides a requirement before it is shown to refuse faulty work on that requirement at or above the rate set for its component's cost of a wrong pass.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R19 Wrong verdicts counted

Every escaped defect and every wrong refusal, however found, is recorded against the check that gave the verdict and the version of the work, and how often each check is wrong can be read from the record.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from)

### R20 The error rate never stops being measured

For every deciding check, evidence of its escaped defects and wrong refusals that does not come from its own verdicts is gathered in every period, in the amount set for its component's cost of a wrong pass, and never falls to none.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R21 Checking matched to cost, never none

For each component, someone, person or agent, named in the record has recorded what a wrong pass would cost, the strength of checking follows from that cost by a rule the organisation has written down, and that strength is never no check at all.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full)

### R22 What each release carries under the method and without a pass

For every release, the record lists which of its components are under the method and every change released in it without a pass from a deciding check.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN7](needs.md#sn7-a-record-others-can-follow), [SN8](needs.md#sn8-adoptable-where-they-are)

### R23 Gaps listed for every release

For every release, the record lists every need no requirement serves, every requirement no deciding check covered, every part of the work no deciding check looked at, and every difference from where it runs recorded as not covered.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN7](needs.md#sn7-a-record-others-can-follow), [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full)

### R41 A counted refusal names the fault

No refusal counts towards a check's strength unless it names the requirement the known fault fails and what that fault made the work do.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R42 Wrong refusals within their rate

No version of a deciding check decides a requirement while that version's recorded wrong refusals on that requirement are above the rate the organisation has set.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R43 Work that does part of what was asked

The faulty work used to show a check's strength includes work that does some of what was asked but not all of it.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R48 Faulty work not chosen by the check's builder

The record shows that whoever built a version of a deciding check did not choose the faulty work that shows its strength, and did not see that work while building.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R50 Not repeating counts against the check

A verdict that does not repeat counts against that check's measured error rate unless the record shows the cause lies in the work.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R56 Missed faults are not new strength

No faulty work that a check's builder has been told about counts towards the strength of a later version of that check.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R58 A pass on faulty work is a wrong verdict

Every pass a check gives on faulty work is recorded as a wrong verdict of that check.

Serves: [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from)

## SN5 Verdicts that can be acted on, contested and learned from

### R24 Refusals that can be acted on

Every refusal by a deciding check names the requirement the work failed and what the work did instead, enough to fix or dispute it, and never reveals that check's implementation or its specific test cases, whatever the cost of a wrong pass.

Serves: [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from), [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R25 What all verdicts together reveal

What a producer can learn of a deciding check from all the verdicts it has been given stays below what would let the producer pass that check without meeting the requirements it decides.

Serves: [SN3](needs.md#sn3-a-pass-they-can-rely-on)

### R26 Disputes open to anyone, ruled by someone independent

Anyone may dispute any verdict, and each dispute is ruled on by someone, person or agent, who neither produced the work nor built the check that gave the verdict and has seen only what that role needs.

Serves: [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from)

### R27 What the intent means, decided by whoever holds the need

Any question of what the intent means that a dispute raises is decided by whoever holds the need, and every ruling, its reason and who or what gave it are recorded.

Serves: [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from), [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it), [SN7](needs.md#sn7-a-record-others-can-follow)

### R28 Every wrong verdict changes the intent or the deciding check

Every escaped defect or wrong refusal of a deciding check closes only with a recorded change to the intent or that check under which the same work would get the right verdict, never by fixing the work alone.

Serves: [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from), [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

### R29 A gap left open is written into the intent

An escaped defect or wrong refusal whose gap in the intent or the deciding check is deliberately left open closes only when that decision is written into the intent, as a non-goal or an open point.

Serves: [SN5](needs.md#sn5-verdicts-that-can-be-acted-on-contested-and-learned-from), [SN2](needs.md#sn2-intent-clear-enough-to-judge-and-check)

## SN6 People's judgement where only people can give it

### R30 The whole and what could go wrong, judged before first use

No deciding check decides for a component until someone, person or agent, named in the record has recorded, against a stated version of its intent, how it serves the system as a whole, what could go wrong, and what its checks cannot see.

Serves: [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength), [SN7](needs.md#sn7-a-record-others-can-follow)

### R31 Gaps and hazards reviewed before each release

Before a release is issued, whoever answers for it has reviewed its uncovered gaps and hazards, or set a rule for issuing releases that covers them, and the record shows which and when.

Serves: [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it), [SN7](needs.md#sn7-a-record-others-can-follow), [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full)

## SN7 A record others can follow

### R33 The chain from release to need

The record keeps every verdict, pass or refusal, and links each requirement to its need, each check to the requirements it covers, each verdict to the check, work and intent versions it ran against, and each release to its verdicts.

Serves: [SN7](needs.md#sn7-a-record-others-can-follow), [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full)

### R34 Whole, and not on the writer's word

Whether the record's links are whole, and what they leave uncovered, is decided by a check of the record, not by its writer, and an outsider can follow them from any release to its needs and recompute the gaps.

Serves: [SN7](needs.md#sn7-a-record-others-can-follow)

### R35 A person answers for each release

Every release names the person who answers for it and records the decision to issue it, made by that person or by a rule they set.

Serves: [SN7](needs.md#sn7-a-record-others-can-follow), [SN1](needs.md#sn1-trust-in-work-no-one-can-read-in-full), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it)

### R36 A release outside its rule goes to the person

A release whose uncovered gaps or hazards fall outside what the rule that issues it covers is decided by the person who answers for it.

Serves: [SN7](needs.md#sn7-a-record-others-can-follow), [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it)

### R64 Unruled assumed meanings shown in the record

The record shows every verdict that rests on an assumed meaning nobody has ruled on, and names that meaning.

Serves: [SN7](needs.md#sn7-a-record-others-can-follow), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

## SN8 Adoptable where they are

### R37 One component at a time

Every requirement here can be met for one component, including existing code with intent for only part of it, with no intent, checks or trace links for any other component.

Serves: [SN8](needs.md#sn8-adoptable-where-they-are)

### R38 Nothing needed beyond the requirements for the component

An organisation needs nothing to put a component under the method beyond what the requirements here ask for that component, with or without a regulator.

Serves: [SN8](needs.md#sn8-adoptable-where-they-are)

### R39 Existing checks stay

Every check or review the organisation keeps, or its regime requires, stays a condition of acceptance until the organisation drops it, and its refusal is never overridden by a pass from a deciding check.

Serves: [SN8](needs.md#sn8-adoptable-where-they-are)

### R40 Existing practice measured against the method

For each check or review the organisation keeps on a component under the method, the record shows what it refused that the deciding checks passed, and what it passed that the deciding checks refused or that later escaped.

Serves: [SN8](needs.md#sn8-adoptable-where-they-are), [SN4](needs.md#sn4-checks-of-known-and-proportionate-strength)

## SN9 Verdicts follow the intent

### R46 After an item of the intent changes

No requirement, check or verdict that traces to an added, changed or dropped item of the intent counts towards acceptance until it is shown to hold against the change.

Serves: [SN9](needs.md#sn9-verdicts-follow-the-intent)

### R65 Requirements and checks read against a new or tightened non-goal

Before a version of the intent that adds or tightens a non-goal is approved, every requirement in that version and every check built from the intent has been read against that non-goal, each one that goes against it has been changed, and the result is recorded with the approval.

Serves: [SN9](needs.md#sn9-verdicts-follow-the-intent), [SN7](needs.md#sn7-a-record-others-can-follow)

### R53 After a definition changes

No item of the intent and no check that uses a term whose definition is added, changed or dropped counts towards acceptance until it is shown to hold against that change.

Serves: [SN9](needs.md#sn9-verdicts-follow-the-intent)

### R54 Shown, not stated

An item is shown to hold against a change only when it again meets, against the change, all that this method asks of a new item of its kind.

Serves: [SN9](needs.md#sn9-verdicts-follow-the-intent), [SN7](needs.md#sn7-a-record-others-can-follow)

### R55 New items traced both ways

Every item added to the intent is linked to the items it traces to and to the existing items that trace to it.

Serves: [SN9](needs.md#sn9-verdicts-follow-the-intent), [SN7](needs.md#sn7-a-record-others-can-follow)

## Open

- The background says which three things every use of the method keeps, and that the rest is added as a wrong pass costs more. The requirements do not yet draw that line: each applies at every level of stakes, for example that disputes are ruled by someone independent ([R26](requirements.md#r26-disputes-open-to-anyone-ruled-by-someone-independent)) and that how often a check is wrong never stops being measured ([R20](requirements.md#r20-the-error-rate-never-stops-being-measured)). Which requirements belong to the three, and which grow with the stakes, is open.
