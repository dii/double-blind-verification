---
kind: intent
status: approved by the holder of the needs on 2026-11-25, through his approval of the intent. He never submitted this page. The intent carries these needs word for word, so his approval of the intent was taken to cover them, and he was told so.
standing: "The needs and the non-goals of the second trial's component C, drafted for the owner to approve or change. Nothing is built from this page until he has approved it. Its requirements and interface are written after that, from the approved needs."
---

# Second trial, component C: when does a repeating event happen?

## What it is

A small program for calendar software. It is given an event's first start, the time zone the event is held in, and a rule for how it repeats, such as "the last Friday of every month". It answers with every time the event happens inside a window of dates.

The rules are written the way the public calendar standard writes them (iCalendar, RFC 5545), so a rule made in another calendar means the same here.

It is small on purpose and hard on purpose. Most faults in this kind of code show on only a few days a year: when the clocks change, at the end of a month, in a leap year. Reading the code tells a reviewer little about those days.

## Needs

**N1 Every occurrence in a window.** I need to give an event's first start, its time zone and its repeat rule, and get every start inside a window I name: in order, and each one once.

**N2 The time on the wall stays the same.** I need an event held at 09:00 in Sydney to stay at 09:00 in Sydney when daylight saving starts or ends. I also need each start as an exact instant, so that two systems agree on when it is.

**N3 One fixed answer for the two odd hours.** When clocks go forward an hour is skipped, and when they go back an hour happens twice. I need a start that falls in either hour to be handled by one stated rule, the same every time.

**N4 Exceptions.** I need to leave out single occurrences, and to add single extra ones.

**N5 The same meaning as everyone else.** I need a rule to mean what the public standard says it means, so that an event made in other calendar software repeats the same way here.

**N6 Bad rules are refused.** I need a rule that is malformed, or that the standard does not allow, to be refused with a reason, and never guessed at.

**N7 It always comes back.** I need an answer within a known time for any rule and any window, including a rule that never ends.

**N8 The same answer everywhere.** I need the answer not to depend on the time zone or language settings of the machine the program runs on.

## What it does not do

- **No calendar files.** It takes one event's rule, not a whole `.ics` file.
- **Nothing finer than a day.** No rule that repeats by the hour, minute or second.
- **No time-zone rules of its own.** It uses the time-zone database installed on the machine.
- **No all-day events and no events without a time zone.**
- **No dates before 1970 or after 2100.**

## What the owner was asked

The owner was asked to approve these needs and non-goals, or to change them. A short comment of approval was enough. He was told that the requirements and the exact input and output would come to him next, written from what he approved.
