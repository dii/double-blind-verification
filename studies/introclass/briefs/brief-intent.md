---
kind: record
status: current
standing: "A brief one kind of seat of the IntroClass study is given, the same for each of the six assignments, with the inputs it names as its only others. seat-run sends the text below this header and not the header. A record of what the seat was told."
---

# Your task: write the intent for a small program

A course set its students a small C program. `inbox/assignment.txt` is the one line that describes it. `inbox/reference.c` is the reference program: what it does is what was meant. `inbox/compare.py` is the rule the course used to decide whether a student's output was right: it looks for the answer in the output and ignores the rest. `inbox/intent-questions.md` is a list of questions the author of an intent answers first.

Write the intent that a builder who never sees the reference program could build from, and that a builder of checks who never sees any program could check against.

1. **Compile and run the reference program** until you know what it does across the inputs a course assignment like this would use.
2. **Answer the questions** of `intent-questions.md` in `ANSWERS.md`, each in a line or two, from what the reference program does and what `compare.py` accepts.
3. **Write `intent.md`**, in this form:
   - `# ` a title, then `## What it is`: two or three sentences.
   - `## Needs`: two to four needs, each `**N1 Short title.** I need ...`, in the words of someone who wants the program.
   - `## What it does not do`: what is deliberately left out, as a short list.
   - `## The interface`: how input is given and what ends it; exactly which words of the output are the answer and what may surround them (what `compare.py` accepts is right; do not ask for more than it does); the range of inputs the requirements hold for, stated exactly; and three worked examples of an input and the answer part of its output.
   - `## Requirements`: three to seven requirements, each `**Q1 Short title.** One sentence a reader can decide pass or fail against. *(N1)*`, numbered Q1 upward, each naming the need it serves. Between them they say everything the program must do inside the stated range, including which answer is right where two could be (equal values, a boundary), and what must not appear in the output.

**Rules.**

- Every requirement must be true of the reference program on every input inside the range you state. Try it. Where the reference program does something odd at the edge of what a course would use, set the range so that the odd part is outside it, and say in "What it does not do" that nothing is required there.
- Say what the program does, never how. Do not copy or describe the reference program's code, and do not mention that a reference program exists.
- Name no technique and no data structure. Plain everyday words.
- The program reads standard input and writes standard output, and is one C file. Say nothing else about how it is built.
