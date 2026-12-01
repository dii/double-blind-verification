---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: rule on the readings the builders assumed

`inbox/intent.md` is the intent of a small program. Four builders worked from it apart from each other: two built the program and two built checks for it. Each wrote down the readings it had to assume, in `inbox/readings/` (one file for each builder). `inbox/reference.c` is the reference program: inside the range of inputs the intent states, what it does is what was meant. `inbox/compare.py` is the rule for recognising a right answer in the output.

1. **List every point** on which at least one builder assumed a reading. Put together the points that are the same.
2. **For each point, find out what was meant**: compile the reference program and run it on inputs that tell the readings apart, and read `compare.py` where the point is about how an answer is recognised. A point that lies outside the range of inputs the intent states is ruled "nothing is required there".
3. **Write `rulings.md`**: for each point, in this form:
   - the point, in a line;
   - the readings, and which builders took which (name them only as "a producer" or "a check builder", never which one);
   - `Ruling:` the reading that is right, as one sentence that could stand in the intent;
   - `Builders agreed: yes` or `no`, and `A builder's reading overruled: yes` or `no`.
4. **Write `intent.md`**: the intent with each ruling's sentence added at the end of the requirement, or the part of the interface, that it settles. Change nothing else, and do not say that a sentence was added.
5. **Write `sentences.md`**: only the added sentences, each with the place it was added (for example "At the end of Q3"). This is what the builders are sent.

Say what the program must do, never how. Do not mention the reference program in `intent.md` or in `sentences.md`.
