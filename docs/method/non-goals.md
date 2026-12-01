---
kind: intent
status: approved
standing: "Part of the system's intent, with needs.md and requirements.md; approved with them, after which it is not edited in place. A non-goal binds like a requirement. Until approved, a draft from which no criteria derive. tools/check_intent.py fails any commit that edits approved text in place."
scope: Double-Blind Verification, the method
author: Dawid Oosthuizen
started: 2026-10-09
approved_on: 2026-12-01
---

# Non-goals

<!-- links:start -->
The method: [what it is](README.md) · [explained](overview.md) · [needs](needs.md) · **non-goals** · [requirements](requirements.md) · [design](decisions.md) · [trace](trace.md) · [definitions](../definitions.md) · [results](../results.md) · [all documents](../README.md)
<!-- links:end -->

What Double-Blind Verification deliberately does not do. A non-goal binds like a requirement, because it is what stops anyone, the author of a check included, adding a requirement nobody asked for. Each says what is not done. IDs are numbered from 1 within this folder; outside it they are cited as "method [NG3](non-goals.md#ng3-it-requires-no-intent-for-code-it-has-not-reached)". From approval an ID is permanent, never reused or renumbered.

## Where the method stops

### NG1 Not how the work is made

The method does not prescribe how the work is produced, by whom, with what tools or practices, or how an emergency change is made and approved.

### NG2 It removes no existing check

The method does not remove or replace any check, review or organisational independence an organisation already runs or a regime requires; whether to drop one is the organisation's decision, on the evidence the method produces.

### NG3 It requires no intent for code it has not reached

The method does not require intent, checks or trace links for any code, component or system before it is applied to the one component at hand.

### NG4 It does not treat work by who produced it

The method does not check, review or accept work differently according to whether a person, an agent or both produced it.

## What a pass does not mean

### NG5 It does not make the judgement

The method helps people judge whether the intent, and the result, are what they need; it never decides that for them.

### NG6 Not a certifier

The method does not certify anything; certification stays with a regime's assessors.

### NG7 Not a proof of correctness

The method does not show the work is right where the intent says nothing or where the check does not look, and it does not see harm that no per-change check written from the intent can see, such as a codebase's maintainability falling across many changes.

## What it defends against

### NG8 Not a defence against insiders

The method keeps the check out of the producer's reach; it does not defend the check against someone other than the producer who has legitimate access to it and sets out to subvert it.

## What work it is for

### NG9 Not a research method

The method does not decide work whose outcome is knowledge rather than a result built to stated intent; a finding enters the method only when it is written as intent.
