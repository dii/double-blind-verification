---
kind: record
status: current; reviewed and approved by the method's author on 1 December 2026
standing: "An explanation of the method for a reader new to it. It binds nothing. It states nothing the background, the design, the requirements or the definitions do not state, and where it differs from them, this file is corrected."
---

# The method, explained

<!-- links:start -->
The method: [what it is](README.md) · **explained** · [needs](needs.md) · [non-goals](non-goals.md) · [requirements](requirements.md) · [design](decisions.md) · [trace](trace.md) · [definitions](../definitions.md) · [results](../results.md) · [all documents](../README.md)
<!-- links:end -->

## In short

Coding agents can now write code faster than people can read it. Double-Blind Verification is a way to decide how far that code can be trusted without anyone having to read all of it.

The code is judged by a check, such as a test suite, that the method calls the deciding check. Two things are kept apart, which is where the name comes from. Whoever writes the code never sees the deciding check. Whoever builds the deciding check never sees the code.

The deciding check is tested too. Before its passes are relied on, it is run on code with known faults, written on purpose by other people or AI agents, never by whoever writes the code or builds the check. This shows how many of those faults the deciding check catches.

An organisation then knows how strong the check behind each pass has been shown to be, and has a record of what was checked and what was not.

This page says code throughout. The method applies to anything handed over to be checked, which the design calls *the work*.

## The problem

Whoever writes the code, a person, a coding agent or both, is called the producer. A producer tends to aim at whatever it can see or change. Once a producer can read or edit the tests that judge its code, passing those tests no longer shows that the code is right.

The usual answer is a person who reads every change. That does not scale as agents write more code. It also leaves no record of what was checked, unless someone writes one.

## Two blinds and a tested check

The method starts from the intent: a written statement of what the code is for and what it must do. The intent is written separately from the code, so that a check can be built from the intent without seeing the code. Each requirement in the intent is one sentence that the code either meets or fails. The intent owner speaks for the people the code serves, and approves the intent.

A check is anything that gives code a verdict, a pass or a refusal, such as a test suite, a static analyser or a review. Of all the checks an organisation runs, the ones whose passes the method relies on are called deciding checks. Three things set a deciding check apart.

**The producer never sees or changes the deciding check.** The producer gets only its verdicts, so the producer cannot read the check's tests and tune the code to them.

**The check builder never sees the code.** The check builder works from the intent, so the check reflects what was asked, not what was built. Later the check builder may be told what the check got wrong, always in the words of the intent. The approved intent is what both of them work from.

**The deciding check is tested before its passes are trusted.** Other people or agents, called makers, write faulty code on purpose. Each piece of faulty code has a known fault, which its maker states. The makers never see the deciding check. There are two kinds of faulty code. For faulty implementations, a maker first writes one correct program of its own from the intent, without seeing the producer's code, and then makes variants of that program, each with one fault. For faulty copies, a maker takes the code the producer handed over and makes variants of it, each with one fault put in. So faulty implementations never depend on the producer's code, while faulty copies need it.

Before any faulty code is run, the organisation sets, for each requirement, how many pieces of each kind there must be and what share of them must be refused. It does this with a cost rule. Someone the organisation names, a person or an agent, records what a wrong pass of this code would cost. A rule the organisation has written down then turns that cost into the numbers, and none of them may be zero. The method leaves it to the organisation how to judge the cost: money, harm, rework or anything else that matters to it. A check's strength on a requirement is the share of that requirement's faulty code it has refused. Whether strength on faulty code predicts how many real faults a check catches has not yet been shown; one of the studies asked, and could not answer it. The design sets out which refusals count; for example, a refusal counts only where the check passes the same code without the fault. A pass on a requirement counts only once the deciding checks for that requirement have refused the set share of each kind.

The two blinds, the producer's and the check builder's, are why the method is called double-blind. In the diagram, as in the design, the code is called *the work*.

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  need(Intent owner states what is needed)
  intent[Intent written and approved]
  work[Producer builds the work]
  check[Someone else builds the check]
  faults[Faulty work tests the check]
  judge[Check judges the work]
  passed{Work passes the check?}
  record[Record lists passes and gaps]
  released(Release approver or their rule decides release)

  need --> intent
  intent --> work
  intent --> check
  check --> faults
  faults --> judge
  work --> judge
  judge --> passed
  passed -->|No, fix or dispute| work
  passed -->|Yes| record
  record --> released
```

## One piece of code

A made-up team is building a calculator.

**The intent.** Requirement 1 says: "For any two whole numbers a and b between minus a billion and a billion, the calculator prints a + b." The team lead is the intent owner, and approves the intent.

**The code and the check.** A check builder writes a test suite for requirement 1 from the intent alone. It checks examples, such as 1 + 1 gives 2, 2 + 2 gives 4, and a million plus a million gives two million. It also checks properties, such as a + b giving the same answer as b + a. All its numbers are positive. This test suite is the deciding check. It holds only right answers; the wrong ones come from the faulty code below. The producer hands over a first version of the calculator, and the check refuses it. The producer fixes the code and hands over a second version, and the check passes it. That pass does not count yet, because the check itself has not been tested.

**Faulty code of two kinds.** Makers from two AI model families read the intent and think of ways a calculator could plausibly be wrong. Each maker first writes a correct calculator of its own, then makes variants of it with one stated fault each. One variant multiplies instead of adding. One joins the digits, so that 1 + 1 gives 11. One drops the minus sign of b, so that 5 + (−3) gives 8. One goes wrong when the sum is above a million. These are the faulty implementations. Other makers take the producer's second version and put one fault into each copy, such as dropping the last digit of the sum. These are the faulty copies. The makers are neither the producer nor the check builder, so neither of those two chooses the faults.

Nobody checks a fault statement unless someone disputes it. A refusal counts only where the check passes that calculator's original, the same calculator without the fault, on requirement 1. So each counted refusal can be put down to the stated fault.

**The share refused.** Before any faulty code was run, the team's cost rule asked for 20 pieces of each kind for requirement 1, and for at least 90 per cent of each kind to be refused. The check refuses 19 of the 20 faulty implementations, the makers' own calculators with a fault, and all 20 faulty copies, the producer's calculator with a fault put in. It missed the calculator that drops the minus sign, because none of its examples or properties used a negative number. So its strength on requirement 1 is 95 per cent and 100 per cent, and both meet the 90 per cent. The missed calculator is recorded against the check as a wrong verdict. The check builder may be told, in the words of the intent, that a negative b was read as positive, and can then strengthen the check without seeing the faulty code. A strengthened check must be tested again on new faulty code before its passes count.

**The pass that counts.** The design sets some further conditions for a pass, such as an approved intent. They hold here, so the pass on requirement 1 counts.

**The record and the release.** The record links each release back to the verdicts, the checks and the intent behind it. The record auditor checks that these links are complete, and lists the gaps: whatever was not checked, decided or ruled on. Here there is one gap: the test machine differs from the machines where the team runs the calculator. The team's release approver answers for each release, and has set a release rule that accepts this gap in advance. No check refused the second version, and its verdicts came out the same each time it was run. So the release rule releases the second version.

## When something goes wrong

The check operator runs the checks. When a check refuses the code, the check operator writes the refusal in the words of the intent: which requirement failed, and what the code did instead. For the calculator's first version, the producer got only this: "Requirement 1 failed: the calculator joined the digits of the two numbers instead of adding them." That is enough to fix the code or to dispute the refusal. A refusal never shows the check's tests.

Anyone may dispute any verdict. An arbiter rules on the dispute. To keep the ruling independent, the arbiter has had no part in the code, the check, the faulty code or the disputed verdict.

Sometimes the intent does not say something. Then everyone building from it records the meaning they assumed: the producer, the check builder and the makers of faulty implementations. Where these assumed meanings differ, the intent owner must rule before any verdict that rests on them counts. The intent owner also sees the meanings that agree, and may overrule any of them. A verdict that rests on an agreed meaning nobody has ruled on counts only where the cost rule allows it. Each ruling is written into the intent as a new version, so the intent becomes clearer. The new version is approved before anything rests on it, and whatever depends on the changed part is checked again.

A verdict can turn out to be wrong. A wrong verdict counts against the check that gave it. The wrong verdict is closed only by a recorded change to the intent or to the check. Fixing the code alone does not close it, so that each wrong verdict improves the intent or the check.

## Where people decide

People decide in two roles. The intent owner approves the intent, and rules on what it means when asked. The release approver decides each release, or sets a release rule that decides instead.

A release rule may release a version only if three things hold: no check refused it, no requirement is undecided for it, and the rule covers every gap and every hazard the record lists. A requirement is undecided for a version when a verdict on it did not come out the same twice and the cause is not yet known. A rule covers a gap when the release approver has accepted that gap in advance. Any version the rule cannot release goes to the release approver.

The release approver may also release a version that a deciding check refused, or a version with no pass. The record then says so. The organisation's existing checks are the checks it already runs, and any that a standard or regulation it works under requires. No one releases a version that an existing check refused, because the method adds to those checks rather than replacing them.

The intent owner for the whole system and each release approver are named people, because a person wants the code at the start and a person answers for it at the end. Any other role, including the intent owner of a single component, may be filled by a person, an agent or an outside party. Each role is defined by what it decides and what it may see.

| Role | What it does |
| --- | --- |
| Intent owner | Approves the intent and rules on what it means. |
| Producer | Writes the code; gets verdicts, never the deciding check. |
| Check builder | Builds a deciding check from the intent, never seeing the code. |
| Maker of faulty implementations | Writes faulty implementations from the intent, never seeing the producer's code. |
| Maker of faulty copies | Puts stated faults into copies of the code the producer handed over. |
| Check operator | Runs the checks and writes each refusal. |
| Release approver | Decides each release, or sets the rule that does. |

The method has five more roles. They are not in the table because the example above does not need them; they keep the process independent, fair and measured rather than doing its main work. The arbiter rules on disputes. The requirements reviewer reviews the intent before it is approved. The spot-checker tests a sample of verdicts by other means, to measure how often the checks are wrong. The record auditor checks that the record's links are complete. The blind relay starts each party and moves files between them by script; of what is recorded about a check, it sees only counts.

## What every use keeps

Not every team needs all of this from the start. Three things make it Double-Blind Verification at any size. The producer never sees or changes the deciding check. Whoever builds that check never sees the code. And the check is tried on faulty code before its passes are trusted. All three rest on a written intent whose requirements pass or fail.

The rest is added as a wrong pass costs more: more faulty code and a higher share refused, both kinds of faulty code from more than one kind of maker, an independent arbiter, sampled verdicts, a full record and its audit, and release rules. A team can start with the three and add the rest when it needs more certainty. The requirements and the design do not yet draw this line: today they ask for all of it in every use. That is an open point.

## What you get

For each release, the record shows what passed, the strength behind each pass, how often its checks have been wrong, and what no check looked at. A reader can follow the record without the code itself. An outsider can trace any release back to the needs it serves, without having to trust whoever wrote the record. Over time, the record shows what each check catches and misses, because every wrong verdict is counted against the check that gave it. The method sits beside the existing checks and removes none of them. The record shows where they and the deciding checks disagree, so the organisation can decide on evidence which checks to keep.

## What the method is not

- It does not say how code is made, or by whom.
- It removes no check or review an organisation already runs.
- It can start with one component; other code needs no written intent.
- It treats all code the same, whoever or whatever wrote it.
- It helps people judge whether the intent and the result are what they need, and leaves that judgement to them.
- It certifies nothing; certification stays with a regulator's or a standard's assessors.
- It is no proof of correctness, and misses harm that no check of a single change can see, such as code growing harder to maintain over many changes.
- It guards the check against the producer, not against an insider who sets out to subvert it.
- It is for code built to a stated intent, not for research whose outcome is knowledge.

## Read more

- [The background](README.md) explains what the method is and why it exists.
- [The design](decisions.md) sets out the rules, conditions and open points.
- [The method's own requirements](requirements.md) state what the method must achieve.
- [The definitions](../definitions.md) give the one meaning of each term.
- [The results](../results.md) report what four early studies counted, and what they do not show.
