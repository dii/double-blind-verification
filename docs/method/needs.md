---
kind: intent
status: approved
standing: "Part of the system's intent, with non-goals.md and requirements.md; approved with them, after which it is not edited in place. A need binds nothing by itself: requirements are decided against, and validation asks whether the requirements meet these needs. No check is built from a need directly. Until approved, a draft. tools/check_intent.py fails any commit that edits approved text in place."
scope: Double-Blind Verification, the method
author: Dawid Oosthuizen
started: 2026-09-14
approved_on: 2026-12-01
---

# Stakeholder needs

<!-- links:start -->
The method: [what it is](README.md) · [explained](overview.md) · **needs** · [non-goals](non-goals.md) · [requirements](requirements.md) · [design](decisions.md) · [trace](trace.md) · [definitions](../definitions.md) · [results](../results.md) · [all documents](../README.md)
<!-- links:end -->

What the organisations that use Double-Blind Verification need, stated by the author of the method from his own work as the owner of projects and repositories in many organisations. Nothing is decided against a need directly; every requirement in `requirements.md` names the need it serves, and validation asks whether the requirements, met, give these people what they need. Terms are defined in `docs/definitions.md`; what this system is, in a few paragraphs, is in `README.md` in this folder.

IDs are numbered from 1 within this folder, in the order the needs appear; outside it they are cited as "method [SN3](needs.md#sn3-a-pass-they-can-rely-on)". Until the intent is approved they may be renumbered on the owner's ruling; from approval an ID is permanent, never reused or renumbered, and a dropped need leaves a gap.

## Scope

This intent covers the method: what it must achieve for an organisation that uses it, as written in this folder and in `docs/definitions.md`.

## The root need

### SN1 Trust in work no one can read in full

Organisations that produce work faster than people can read it need to know whether, and how far, each piece can be trusted, whoever or whatever produced it, without anyone having to read all of it.

## Intent

### SN2 Intent clear enough to judge and check

Organisations need what they ask for stated apart from the work, clearly enough that they can judge it is what they want, a check can be built from it, and they can see where it is unclear.

## The check

### SN3 A pass they can rely on

Organisations need a pass they can rely on: from a check the producer cannot reach or shape, which the producer cannot pass without doing what was asked, testing the released work where it runs.

### SN4 Checks of known and proportionate strength

Organisations need to know how much each check has been shown to catch, how often it is wrong, and what no check covered, with that strength matched to what a wrong pass would cost.

## Verdicts

### SN5 Verdicts that can be acted on, contested and learned from

Organisations need every verdict explained enough to fix the work or to dispute it, and every failure, a wrong pass or a wrong refusal, to improve the intent or the check.

## People

### SN6 People's judgement where only people can give it

Organisations need people's judgement spent on the system as a whole, on what could go wrong, and on where the intent or the checks are unclear.

## The record

### SN7 A record others can follow

Organisations need a record of what was asked, what checked it, what was accepted and refused, and what was not covered, that the person who answers for it and an outsider, a regulator included, can trace without trusting the writer.

## Adoption

### SN8 Adoptable where they are

Organisations need to adopt the method one component at a time, including code that already exists, without first writing intent for all of it; with or without a regulator; adding to a regime rather than replacing it; and deciding from their own results what existing practice to keep.

## Change

### SN9 Verdicts follow the intent

Organisations need to stop relying on a check or verdict once the intent it rests on has changed, until it has been shown to still hold.

## Open

- [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it) names three places for people's judgement. The requirements make only two roles a person by necessity: whoever holds the system's needs, and whoever answers for a release. The need's text is left as it is for version 0.1.
- [SN3](needs.md#sn3-a-pass-they-can-rely-on) speaks of "testing the released work where it runs". A check may also be an analyser, a proof or a review, and the need's words do not yet cover those.
- Only organisations are named as those the method serves. An assessor and the person who answers for a release appear only inside [SN7](needs.md#sn7-a-record-others-can-follow), and a person whom a wrong pass would harm is not named.
