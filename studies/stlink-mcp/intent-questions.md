---
kind: record
status: current
standing: "The questions the author of this study's intent answers before writing it, as the design asks (an author answers the organisation's list of questions on the edges of the interface). Questions only: none carries an answer. Binding on the intent's author."
---

# Questions the intent's author answers first

Answer each from the material you were given. Where the material does not settle it, say so: that point goes to the person who holds the needs.

**What the tool is given**

1. Which arguments does each tool in scope take, which are required, and what is the default of each one that is not?
2. What happens when a required argument is missing?
3. What happens when an argument is given that the tool does not have, for example a misspelt name?
4. What happens when an argument has the wrong kind of value: text where a number is expected, a negative number, a number too large, an empty text?
5. In which written forms is an address or a length accepted (decimal, hexadecimal with or without a prefix, upper or lower case), and what happens with any other form?
6. How is a file named: must the path be absolute, is a home-directory shorthand accepted, what happens when the file does not exist or is a directory?
7. How is a probe named, does the case of its serial matter, and what happens when the named probe is not attached?

**What is attached and installed**

8. What happens with no probe attached, with exactly one, and with more than one when the call names none?
9. What happens when ST's tools are not installed, when the install is incomplete, and when the setting that names the install points somewhere wrong?
10. Which settings does the server read when it starts, what is a bad value for each, and what happens on a bad value?
11. What happens when one of ST's tools fails, prints something unexpected, or does not answer?

**What comes back**

12. What does every result contain, on success and on each kind of failure?
13. When is a result verified, when unverified, when failed? Give the rule, not examples.
14. What may a result never claim?

**What the tool may do to the board**

15. For each tool in scope: may it reset the target, may it halt the core, may it write anything? Under which conditions?
16. In which order are checks made: which refusals must come before the probe or the target is touched at all?
17. How would someone watching only ST's tools being called tell that a tool had touched the probe or reset the target?

**Limits**

18. Which limits does each tool in scope have (sizes, counts, times), and what happens at and beyond each?
19. What is deliberately not done by the tools in scope?
20. What in the material contradicts something else in the material?
