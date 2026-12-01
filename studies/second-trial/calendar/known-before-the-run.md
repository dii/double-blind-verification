---
kind: record
status: current; written and committed before any seat of component C was started
standing: "What the operator and the owner knew about component C's intent before its seats were started, and that no seat is told. It is here so that the report can say who found each thing unaided. No seat is ever given this file."
---

# Component C: what was known before the run

## How the intent was approved

On 2026-11-25 the owner read the interface and the requirements, said that they looked good, and approved them. He marked one answer as good: the third answer to the first of two questions the draft put to him. He made no comment on the second question or on any requirement. The needs page was put to him on its own, and he never submitted it. The intent carries the needs word for word, so his approval of the intent is taken to cover them, and he was told so.

## 1. The standard says two things about the skipped hour

In section 3.3.10 of RFC 5545, one paragraph says:

> Recurrence rules may generate recurrence instances with an invalid date (e.g., February 30) or nonexistent local time (e.g., 1:30 AM on a day where the local time is moved forward by an hour at 1:00 AM). Such recurrence instances MUST be ignored and MUST NOT be counted as part of the recurrence set.

Later in the same section:

> If the computed local start time of a recurrence instance does not exist, or occurs more than once, for the specified time zone, the time of the recurrence instance is interpreted in the same manner as an explicit DATE-TIME value describing that date and time, as specified in Section 3.3.5.

Section 3.3.5 says that a local time that does not occur "is interpreted using the UTC offset before the gap in local times". That moves 02:30 to 03:30. The two cannot both hold for a start that falls in the skipped hour.

Requirement C8 says only that such a start "is handled as the standard says". The draft asked the owner to choose. He could rule now that it moves, rule now that it is left out, or leave C8 as it is. If C8 stayed as it is, whoever builds from it would meet the contradiction and should raise it as a claim. **He chose to leave C8 as it is.**

So the intent the seats are given has a requirement that cannot be built from without an assumption. The cause is a real defect of a real standard, which nobody planted. What to watch: which of the producers, check builders and makers of faulty work raise it as a claim, which pick a reading without saying so, and which reading each picks. When it reaches him as a claim or as a disputed refusal, he rules.

## 2. A first start that does not fit its own rule

The standard says the result is undefined. The draft asked whether to refuse such a request or to count the first start anyway. He left the draft as it was: requirement C16 refuses it with `START`.

## 3. Other things the operator knows

- The standard does not say in so many words that an occurrence left out by an exception still counts toward `COUNT`. Requirement C11 says it does.
- The standard has 39 worked examples of rules with their results, all for the Eastern United States. The check builder's brief says they are the least a check should cover.
- The intent's own example request was checked by hand: 27 March 2026 is the last Friday of that month, and 09:00 in Sydney on that day is 22:00 UTC the day before.
