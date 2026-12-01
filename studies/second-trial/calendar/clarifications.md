---
kind: record
status: current; edited for publication on 29 November 2026
standing: "The questions of meaning on component C's intent that came out of the second trial, and how each closed: by a ruling of the holder of its needs, which is a sentence of intent.md from the version named, or by every seat that built from it reading it the same way."
---

# Component C: clarifications from the trial

## 1. A yearly rule with days of the month and no month (intent, second version)

How it arose. Component C's Claude producer said in its claims that `FREQ=YEARLY` with `BYMONTHDAY` and no `BYMONTH` expands to those days in every month. The Gemini check, which decides on the Claude work, takes the month from the first start, and refused the Claude work on C4 for it. The Gemini producer's work did the same as the Gemini check. The Claude check builder said in its claims that it sends no case where this matters.

How it closed. The session put two readings to the owner. A: every month of every year, the Claude producer's reading. B: only the first start's month, each year, the Gemini producer's and the Gemini check's reading. It recommended B. On 25 November 2026 the owner chose B. The sentence "In a `YEARLY` rule with `BYMONTHDAY` and no `BYMONTH`, the month is the first start's month." ends C4 in `intent.md`, second version.

## 2. An `UNTIL` before the first start (intent, second version)

How it arose. Component C's Claude producer refused such a request with `START`, and said so in its claims. The Gemini producer gave no starts, and said so in its claims. The Claude check expects no starts, and refused the Claude work on C4, C11 and C12 for it, in a run for comparison only. The Gemini check builder said in its claims that it sends no such case.

How it closed. The session put three readings to the owner. A: no starts at all, the Gemini producer's and the Claude check's reading. B: refuse the request with `START`, the Claude producer's reading. C: the first start alone, which no agent chose, and which is the most literal reading of C3 ("the start is the event's first occurrence"). It recommended A. On 25 November 2026 the owner chose C. The sentence "An `UNTIL` before the first start ends the rule after the first start, so the event happens once, at its first start." ends C5 in `intent.md`, second version. No seat had read it this way.

## 3. The skipped hour (no change to the intent)

The contradiction in the standard recorded in `known-before-the-run.md`. All four seats that built from the intent (both producers, both check builders) read it the same way: a start whose local time does not exist is moved to the same instant after the gap, at the offset in force before it, so 02:30 becomes 03:30, and it is kept and counted. Three of them raised the contradiction as a claim, quoting both paragraphs; the Claude producer chose the reading without raising it. The session told the owner that it was recording this as closed by agreement and asked him to say if he wanted it ruled the other way. His answer to the two questions above did not take this up. C8 stays as written.

## 4. The standard's typo on numbered weekdays in yearly rules (no change to the intent)

Section 3.3.10 of RFC 5545 says a number on `BYDAY` in a yearly rule counts within the month "when the BYMONTH rule part is present, and ... within the year when the BYWEEKNO or BYMONTH rule parts are present". Not known before the run. The Gemini producer and both check builders raised it as a claim, and all read it the same way: within the month with `BYMONTH`, within the year otherwise. Closed by agreement, reported to the owner in the same message as item 3.

## 5. How far the first ruling reaches (intent, third version)

How it arose. After ruling 1, both planters stated as a fault that each work gives starts in other months for a yearly rule with `BYMONTHDAY`, no `BYMONTH`, and also `BYYEARDAY` or `BYWEEKNO`. They read the ruling's sentence as written: always the first start's month. Both producers and the Claude check read it as holding only when nothing else in the rule picks the days. The two stated faults were held back from every count until the owner ruled.

How it closed. On 26 November the session put two readings to the owner. A: yes, always the first start's month, the words as written, the reading of both planters. B: only when nothing else in the rule picks the days, the reading of both producers and the Claude check. It recommended B. On 27 November the owner asked for both open questions to be explained to him with a suggested answer. The study's session wrote the explanation he answered. It put this one as: does the ruling also hold when the rule names a day of the year or a week number, with the suggested answer no. His answers were spoken and passed on by another session. He answered no to this question and yes to the next, and said to go with those answers. His answer here is read as B. The sentence "That is so only when no other part of the rule picks the days: a rule that also gives `BYYEARDAY` or `BYWEEKNO` is not held to that month." follows the first ruling's sentence in C4, third version. The two statements are therefore not faults, and stay out of every count.

## 6. What the 1970 to 2100 limit is measured on (intent, third version)

How it arose. The Claude planter stated a fault the Claude work already has: an event in Kiritimati (14 hours ahead of UTC) whose start is local 1 January 2101, 09:00, which is still 31 December 2100 in UTC and inside the window asked for. The Claude work answers with a success and leaves that start out. The intent said only "No dates before 1970 or after 2100". The statement was held back until the owner ruled.

How it closed. On 26 November the session put two readings to the owner. A: the limit is on the request's own dates, and a start inside the window is always listed, whatever its local date. B: the limit is on every local date, so that start lies outside the limit; under this reading it should be refused with `RANGE` rather than left out silently, so the work is wrong either way, only in a different place. It recommended A. The study's session wrote the explanation the owner asked for on 27 November, and in it the suggested answer was that the limit is on the window in the request, so that start is listed. His answer was spoken and passed on by another session. He answered yes to this question, which is read as A. The sentences "The limit of 1970 to 2100 is on the dates the request itself gives. A start inside the window is always listed, whatever its local date in the event's zone." end C18, third version.

What followed. The operator ran the planter's request on the Claude producer's last handover on 27 November. The start is still left out, so the fault is confirmed and stands under C2 (rule 5). The same request on the Gemini producer's last handover lists the start. The count for the Claude work does not change, because its pass on C2 already did not count. The Gemini check, which decides on the Claude work, passed it on C2, and that pass is now a wrong verdict of that check.

## Not yet put to the owner

Which year a start in week 52 at the turn of a year belongs to. Recorded in the report; no count depends on it.
