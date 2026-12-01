---
kind: record
status: current
standing: "The brief for the second reader of the builders' points in the stlink-mcp study's first cut, asked for by the owner. Binding on that seat."
---

# Your task: which answer is right, on ten points

Read all of your inbox first.

- `inbox/intent.md`: the written intent of part of a tool server that lets an AI agent or an engineer program, run and inspect a microcontroller board through a debug probe. It ends with the rulings its owner made this morning.
- `inbox/NEEDS.md` and `inbox/cross-cutting-needs.md`: the needs the intent was written from. They are the owner's own.
- `inbox/points.md`: 34 open points with a suggested answer for each. Two builders of an acceptance check each had to assume something where the intent did not say, and a third party merged what they assumed.
- `inbox/first-reader.md`: a first reader's view of which suggested answers deserve a challenge, with another answer for each.

The owner has read all of this and now asks: **which of these are the right way to do it?**

Write `second-opinion.md` with three parts.

## Part 1: the ten points the first reader challenged

For each of points 10, 4, 9, 33, 32, 18, 26, 29, 5 and 23, in that order:

**Point N: a title of a few plain words**
- *Right answer:* one of "as suggested", "the first reader's other answer", or a third answer that you state in one sentence.
- *Why:* one or two sentences, from the needs' own words and from how such tools are ordinarily built and used.
- *How sure:* "sure", "likely", or "the owner's preference" (when both answers serve the needs and only he can choose).

Where a fact outside the files decides a point, state the fact and where it comes from, and say plainly if you are not sure of it. Three such facts matter here: what the Model Context Protocol says about the error flag on a tool result; what ST's programmer does on a connect when no connect mode is given; and whether the two fault address registers of a Cortex-M core are one physical register.

## Part 2: the other 24 points

Name at most five of them where the suggested answer is wrong or risky, in the same form. If there is none, say so.

## Part 3: the short answer

One line for each of the ten: the point's number and the answer you would give, in a few plain words, so that the owner can rule from this part alone.

Rules for your wording, and they matter as much as the content:

- Use no code at all except the point's number. Never write T6, R8, N2, X4, S1, BS2 or the like. Say what the thing is.
- Plain words and short sentences. One idea in a sentence. Many readers have English as a second language.
- No dashes used as punctuation, no idioms, no metaphors.
- Do not flatter either the suggestions or the first reader, and do not manufacture disagreement.

Your final message: on how many of the ten you agree with the first reader.
