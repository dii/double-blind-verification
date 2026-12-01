---
kind: intent
status: frame
standing: "The background for this system's intent: it tells a reader with no context what the needs, non-goals and requirements are about. It binds nothing: nothing is decided against it. Independent readers get it with the three intent files; it is not approved."
---

# Double-Blind Verification: what this is

<!-- links:start -->
The method: **what it is** · [explained](overview.md) · [needs](needs.md) · [non-goals](non-goals.md) · [requirements](requirements.md) · [design](decisions.md) · [trace](trace.md) · [definitions](../definitions.md) · [results](../results.md) · [all documents](../README.md)
<!-- links:end -->

Terms are defined in `docs/definitions.md`. The method's intent is three files in this folder: `needs.md`, `non-goals.md` and `requirements.md`. How the method meets them is `decisions.md`.

Double-Blind Verification is a method for deciding whether development work can be trusted: how intent is made checkable, so that people can judge it against what they need, how the check is built and tested before it is trusted, how acceptance is decided and recorded, and how a failure feeds back into the intent or the check. The check that decides is one the producer can have run on its work, but cannot see, edit or influence. It exists because whatever a producer can see or change becomes the thing it optimises for. Once a coding agent can read or edit the tests that judge it, a passing test stops being evidence that the work is correct. The common answer to this is a person reading every change, which does not scale as agents produce more code, and which leaves no record of what was checked unless someone writes one.

Double-Blind Verification moves the deciding check out of the producer's reach, requires that check to be shown to work before anything is trusted to it, and keeps people at the two ends: deciding what a system must do, and answering for each release. People or agents may do everything in between, including showing the check works and ruling when the check and the producer disagree. Acceptance rests on a check that has itself been tested on faulty work, as regulated industries already qualify a tool before trusting its output. The method's independence, by what each role has seen, adds to the independence by people and organisation that those industries require; it does not replace it.

## Why this method exists

Today's engineering processes were designed for people producing the work and people reviewing it, with automated, deterministic checks alongside. Agents have changed both. Producers are now cheap and fast, and their work passes more checks than it deserves to. Reviewers can be cheap too, if they are agents, but how good their review is remains in question, and review by people does not scale to what agents produce. A process built on people reading what people wrote cannot simply be run faster. The same change may make affordable what was once too costly outside regulated work: tracing every requirement to its need and every check to its requirement. This method redesigns how work is accepted for that world.

This, and what the research shows will still hold (`../literature.md`), inform the needs in `needs.md`; they are not a formal trace. The needs are the root of the traceability chain.

## Traceability

The chain starts at the needs. Each requirement names the need it serves; each design decision names the requirements it serves; each check names the requirements it covers; and each result names the check, the version of the work and the version of the intent it was run against. The chain runs both ways, so it shows what was never covered as plainly as what was: a need no requirement serves, a requirement no check covers, code no check ran.

A non-goal is not a link in the chain. It marks where the chain stops on purpose, so that what was left out deliberately can be told from what was missed, and nothing below may go against it. When an item changes, every item that traces to it is unverified until it has been read against the change, and a new item is traced both ways before anything rests on it. A non-goal or a definition has no links, so when one is added or tightened, every item below is read against it.

This is ordinary systems engineering, and regulated industries have long required it. Elsewhere it was rarely kept, because writing and maintaining the links by hand cost more than most projects would pay. The method keeps that chain for every project, regulated or not, and what it costs is still to be measured. A link an agent writes is a claim like any other, so the links are kept in a form a tool can check, and the tool, not the writer, says whether the chain is whole.

## How it is offered and the rules it follows

The method sits after whatever produces the work, whether a person, an agent, or a platform running many agents, and beside the checks an organisation already runs. It is meant to inform how an organisation develops: its evidence shows what each check catches and misses, and an organisation may change its process on that evidence. Using the method does not require it to. It says which checks a pass may rest on: those the producer cannot reach, built from what was asked for, and shown to refuse wrong work before they are trusted.

**How the method is offered**, a constraint on its delivery rather than a reason it exists: better practice is shown, not imposed, and fits organisations where they are, of any size, down to one person. The method requires nothing to be removed first; the evidence from the organisation's own work may show what can go, and that decision is the organisation's. It starts where the organisation is: one component at a time, with or without a regulator, and with the people and tools it already has.

**What every use keeps, and what grows with the stakes.** Three things make it Double-Blind Verification at any size: the producer never sees or changes the deciding check; whoever builds that check never sees the code; and the check is tried on code with known faults before its passes are trusted. Each rests on a written intent whose requirements pass or fail. The rest is added as a wrong pass costs more: more faulty code and a higher share refused, both kinds of faulty code from more than one kind of maker, an independent arbiter, sampled verdicts, a full record and its audit, and release rules. A team can start with the three and add the rest when it needs more certainty. Version 0.1 does not yet draw this line: its requirements and design ask for all of it in every use. That is an open point.

**Rules the method follows:** test what is released, where it runs; no check proves the work correct, so the record shows what was not checked; checking matches what a wrong pass would cost, and never falls to zero, or the failure rate stops being measurable; the same path applies whoever produced the work; and a pass rests on what the work does, comes out the same when the check is run again, and counts for as much as the check has been shown to catch. A judgement that has not been shown in this way, a person's or a model's, can inform whoever releases, but is never recorded as a pass. The separation is against the producer of the work, person or agent, reaching the check to pass its own work; it is not a defence against someone trusted with the check who sets out to subvert it.

The method does not say what code people read or write. It asks for their judgement on the need, on what could go wrong, and on which checks exist and what they cannot see. Whether an organisation drops a review it runs today is its decision, on the evidence the method produces (the non-goals, and how the method is offered, above).

**Direction, not scope.** The method is designed not to rule out where software development is heading, and nothing in this paragraph is decided against. At the root of any work is a person who wants something; at the end, whoever holds that need judges what arrived and someone answers for it. Everything between is a set of roles, each defined by what it decides and what it may see, and any role can be filled by a person or an agent. Who fills each role changes as agents are shown able to fill it, the way the check is shown to work; the structure does not change. People who want to write code can, and their code takes the same path as anyone else's. Repeated failure gives the organisation the evidence to change who or what fills a role, not only the work it produced. The people responsible for a system understand it and change it through its intent rather than its code, as code becomes a build output that people rarely read, with intent and checks as the real source. People stay at the edges (the need, the final judgement, the accountability) and on the loop, watching how the whole performs, rather than in it.
