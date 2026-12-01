---
kind: intent
status: approved by the holder of its needs on 2026-11-25; third version, with his two rulings of that day (yearly rules without a month; an UNTIL before the first start) and his two of 2026-11-27 (how far the first of those reaches; what the 1970 to 2100 limit is measured on)
standing: "The intent of the second trial's component C: its needs and non-goals, its interface and its requirements. Approved by the owner, who holds its needs, on 2026-11-25. The seats started before his two rulings of that day were given the first version. In those rulings he chose B on the first question and C on the second. Every seat after them was given the second version, with the text of the standard beside it. The third version adds his two rulings of 2026-11-27, given after the trial had ended. In them he answered no to the third question and yes to the fourth. No seat was given the third version."
---

# Second trial, component C: when does a repeating event happen?

## What it is

A small program for calendar software. It is given an event's first start, the time zone the event is held in, and a rule for how it repeats, such as "the last Friday of every month". It answers with every time the event happens inside a window of dates.

The rules are written the way the public calendar standard writes them (iCalendar, RFC 5545), so a rule made in another calendar means the same here. In this intent "the standard" means that document. Its text is given to whoever builds from this intent.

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

## The interface

One program, written in Python 3 with its standard library only. It reads requests on standard input, one JSON object on each line, and writes one JSON object on standard output for each request, in the same order. It reads no other input and writes no files.

A request:

```json
{"start": "2026-03-27T09:00:00", "zone": "Australia/Sydney", "rule": "FREQ=MONTHLY;BYDAY=-1FR", "except": ["2026-04-24T09:00:00"], "extra": ["2026-05-01T09:00:00"], "from": "2026-01-01T00:00:00Z", "to": "2027-01-01T00:00:00Z"}
```

| Field | Meaning |
| --- | --- |
| `start` | The first start, as local date and time in the event's zone: `YYYY-MM-DDTHH:MM:SS` |
| `zone` | The event's time zone, by its name in the time-zone database, such as `Australia/Sydney` or `UTC` |
| `rule` | The repeat rule, as the standard writes the value of `RRULE` (its section 3.3.10). May be left out: then the event happens once |
| `except` | Local dates and times to leave out, in the event's zone. May be left out |
| `extra` | Local dates and times to add, in the event's zone. May be left out |
| `from`, `to` | The window, as two instants in UTC: `YYYY-MM-DDTHH:MM:SSZ`. A start is inside when it is at or after `from` and before `to` |

An answer, on success:

```json
{"ok": true, "starts": [{"local": "2026-03-27T09:00:00", "utc": "2026-03-26T22:00:00Z"}]}
```

An answer, on refusal: `{"ok": false, "error": "RULE", "reason": "COUNT and UNTIL are both given"}`. The `reason` is free text for a person. The `error` is one of:

| `error` | When |
| --- | --- |
| `FORMAT` | The line is not a JSON object, a needed field is missing, a field has the wrong type, there is a field not named above, or a date and time is not in the form given |
| `ZONE` | The zone is not in the time-zone database |
| `RULE` | The rule is malformed, or is one the standard does not allow |
| `UNSUPPORTED` | The rule is one the standard allows and this program does not do: a `FREQ` of `HOURLY`, `MINUTELY` or `SECONDLY`, or a `BYHOUR`, `BYMINUTE` or `BYSECOND` part |
| `START` | The first start does not fit its own rule |
| `RANGE` | A date is before 1970 or after 2100, `to` is not after `from`, the window is longer than 10 years, or the answer would hold more than 5,000 starts |

Of the rule parts in the standard, the program does `FREQ` (`DAILY`, `WEEKLY`, `MONTHLY`, `YEARLY`), `INTERVAL`, `COUNT`, `UNTIL`, `BYMONTH`, `BYWEEKNO`, `BYYEARDAY`, `BYMONTHDAY`, `BYDAY`, `BYSETPOS` and `WKST`.

## Requirements

**C1 One answer for every request.** Each line received gets exactly one answer line, in the order the lines arrived, whatever the line holds. *(N1, N7)*

**C2 Every start in the window, once, in order.** A successful answer lists every start of the event that is inside the window and no other, each once, in order of time. *(N1)*

**C3 The first start is the first occurrence.** The `start` is the event's first occurrence and counts as the first one toward `COUNT`, as the standard says. *(N1, N5)*

**C4 A rule means what the standard says.** For the rule parts this program does, the starts are the ones the standard's section 3.3.10 gives: what each part means, the order in which the parts are applied, which parts add starts and which remove them for each `FREQ`, and what is taken from the first start when the rule does not say. In a `YEARLY` rule with `BYMONTHDAY` and no `BYMONTH`, the month is the first start's month. That is so only when no other part of the rule picks the days: a rule that also gives `BYYEARDAY` or `BYWEEKNO` is not held to that month. *(N5)*

**C5 The end of a rule.** `COUNT` and `UNTIL` end a rule as the standard says. `UNTIL` is a UTC date and time, and a start at exactly that instant is still in. A rule with neither repeats without end. An `UNTIL` before the first start ends the rule after the first start, so the event happens once, at its first start. *(N5)*

**C6 Dates that do not exist are left out.** Where a rule lands on a date that does not exist, such as 30 February, there is no start, and it is not counted toward `COUNT`. *(N5)*

**C7 The time on the wall stays the same.** Every start that comes from the rule has the same local time of day as the first start, in the event's zone, whatever daylight saving does between them. The two odd hours of C8 and C9 are the only exceptions. *(N2)*

**C8 The skipped hour.** A start whose local time does not exist, because the clocks went forward over it, is handled as the standard says. *(N3, N5)*

**C9 The repeated hour.** A start whose local time happens twice, because the clocks went back over it, is the first of the two, as the standard says. *(N3, N5)*

**C10 Local time and instant agree.** For every start, `local` is its date and time in the event's zone and `utc` is the same moment in UTC, by the time-zone database on the machine. *(N2)*

**C11 Exceptions are left out.** A start whose local date and time is in `except` is not in the answer. It still counts toward `COUNT`. *(N4, N5)*

**C12 Extras are added.** Each date and time in `extra` is a start of the event. One that the rule also gives appears once. One that is also in `except` is left out. *(N4, N5)*

**C13 A bad request is refused.** A request that is not as the interface describes gets the refusal the interface names, and no starts. *(N6)*

**C14 A bad rule is refused.** A rule that is malformed, or that the standard does not allow, gets `RULE`. That includes: no `FREQ`; a part given twice; a part or value the standard does not have; a value outside its allowed numbers; `COUNT` and `UNTIL` together; a part the standard forbids for that `FREQ`; `BYSETPOS` with no other `BY` part; a number on `BYDAY` where the standard forbids one; an `UNTIL` that is not a UTC date and time. *(N6)*

**C15 What it does not do, it says.** A rule the standard allows and this program does not do gets `UNSUPPORTED`, and is never answered as if the part were not there. *(N6)*

**C16 A first start that does not fit its rule is refused.** The standard leaves the result undefined when the first start does not match the rule. This program refuses such a request with `START`. *(N6)*

**C17 It answers in time.** Every request is answered within 2 seconds, including a rule that never ends and a rule that can never give a start. *(N7)*

**C18 Its limits are refusals.** A request outside the limits (dates, length of window, number of starts) gets `RANGE`, and never a shortened list. The limit of 1970 to 2100 is on the dates the request itself gives. A start inside the window is always listed, whatever its local date in the event's zone. *(N1, N7)*

**C19 The machine's settings do not matter.** The same request gets the same answer whatever the machine's own time zone, language and regional settings are. *(N8)*

**C20 The same request, the same answer.** A request gets the same answer bytes every time it is sent, whatever was sent before it. *(N8)*
