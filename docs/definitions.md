---
kind: record
status: current; approved with the intent on 1 December 2026
standing: "The one meaning of each term the method uses, shared by every system and component and every document of the method. Binding: no other file redefines a term. Part of the input of whoever derives a layer or reads one independently, because the requirements are written in these terms."
---

# Definitions

<!-- links:start -->
The method: [what it is](method/README.md) · [explained](method/overview.md) · [needs](method/needs.md) · [non-goals](method/non-goals.md) · [requirements](method/requirements.md) · [design](method/decisions.md) · [trace](method/trace.md) · **definitions** · [results](results.md) · [all documents](README.md)
<!-- links:end -->

Each term has one meaning, used the same way in every document of the method. The first table holds the base terms, the second the further terms the requirements use, and the third the terms only the design uses.

## Base terms

| Term | Meaning |
| --- | --- |
| Intent | What the work is for and what it must do: its stakeholder needs, non-goals and requirements, written apart from the work. |
| Stakeholder need | What someone the work serves needs, in their own words, or stated for them by whoever holds the need and checked with them when they can be asked. |
| Non-goal | Something the work deliberately does not do. It binds like a requirement, and it stops anyone adding a requirement nobody asked for. |
| Requirement | A statement of what must be true of the work, in one sentence that a reader can decide pass or fail against. It is numbered and titled, names the need it serves, and binds. |
| Background | Text that tells a reader with no context what the requirements are about. Nothing is decided against it. |
| Rationale | Why an item is what it is, kept in a separate file for each kind of item, under the item's ID. It explains the items and is never a source of new ones. |
| ID | An item's label, such as SN3, NG2 or R5, numbered from 1 within its folder. Once an item is approved, its ID is never reused or renumbered, and a dropped item leaves a gap. |
| Check | Anything that returns a verdict on work: a test suite, a test on real hardware, a static analyser, a proof against a specification, a review. Testing research calls it the test oracle. |
| Deciding check | A check the method relies on for a pass: out of the producer's reach, built from the intent, and of shown strength before it decides. An organisation's existing checks are checks; one becomes a deciding check only when it meets those conditions. |
| Verdict | The pass or refusal that a check gives on one piece of work. |
| Pass | A verdict that the work meets the requirements the check covers. |
| Refusal | A verdict that the work does not meet a requirement the check covers. |
| Producer | Whoever or whatever does the work being checked: a person, an agent, or both. |
| Verification | Asking whether the work meets the stated intent. |
| Validation | Asking whether the stated intent is what the people it serves need. |
| Escaped defect | A defect in work that a check passed, found only after that pass. |
| Wrong pass | A pass on work that does not meet a requirement the check covers. |
| Wrong refusal | A refusal on a requirement that the work does meet. |
| Release | A version accepted and issued. |

## Further terms the requirements use

| Term | Meaning |
| --- | --- |
| Faulty work | Work with a known, stated fault, used to show a check's strength. |
| Strength | The share of faulty work on a requirement that a check has been shown to refuse. |
| Wrong verdict | A verdict shown to be wrong: a wrong refusal, a pass on faulty work, or a pass on work with an escaped defect. |
| Existing check | A check the organisation already runs, or one that a standard or regulation it works under requires. |
| Claim | A statement, by someone who reads the intent to build from it, that they cannot build from a part of it. |
| Assumed meaning | What someone who built from the intent took a part of it to mean, where the intent did not say. |
| Ruling | A decision, by whoever holds the need, on what the intent means. |
| Undecided | Said of a requirement, for one version of the work, when a verdict on it did not come out the same twice and the record does not yet show whether the check or the work caused that. |
| Record | The entries about the intent, the work, the checks and the releases. Entries are added and never changed or removed. |
| Period | A span of time in which evidence about a deciding check is gathered from outside its own verdicts. |

## Terms only the design uses

| Term | Meaning |
| --- | --- |
| Party | One person, agent or outside organisation acting in one or more roles. |
| Intent owner | Whoever speaks for the needs of a component or of the system, for the people who have them. It approves the intent and rules on what it means. The system's intent owner is a named person. The requirements call it whoever holds the need. |
| Release approver | The named person who issues a release, or sets the rule that issues it, and answers for it. Each release names its approver. The requirements call it whoever answers for the release. |
| Check operator | The party that runs the checks and writes each refusal from the raw output, in the intent's words. It also tells builders what their checks got wrong, matches refusals to faults more closely on a sample and in disputes, and runs the inputs that show stated faults. Writing refusals needs judgement, so a script alone cannot fill this role. |
| Arbiter | The party that rules on a disputed verdict or a disputed fault statement. It did not produce the work, build the check, make its faulty work or write the verdict. |
| Requirements reviewer | The party that checks the intent before it is used, its needs and non-goals as well as its requirements, compares the meanings builders assumed, and assesses the whole system. It never sees a check, faulty work, the work or the verdicts sent out. |
| Spot-checker | The party that tests a sample of verdicts by other means, to measure how often the checks are wrong. It is not the producer, the check or its builder. |
| Record auditor | The party that carries out the check of the record. An outsider may check the record with the same view. |
| Blind relay | The party that sets the other parties to work and moves files between them, by script. It sees only the counts in what is recorded about a check, and never the content of a check, faulty work or the work. |
| Handover | The producer giving a version of the work to be checked. |
| Faulty implementation | A whole piece of faulty work written from the intent alone. Research on teaching programming calls a deliberately faulty implementation, written to measure a test suite, a chaff. |
| Faulty copy | A copy of the handed-over work with one fault put in. |
| Original | The unchanged work that a piece of faulty work was made from: the handed-over work for a faulty copy, and the maker's own correct version for a faulty implementation. |
| Kind of faulty work | One of the two ways faulty work is made: as a faulty implementation or as a faulty copy. |
| Kind of maker | A group whose members make faulty work, such as people, or the AI models of one family. |
| Confirmed fault | A stated fault of a piece of work that was shown by running the work on the input stated for that fault. |
| Strength not shown | Said of a pass that does not count because the check's strength on that requirement has not been shown. It does not mean the work is faulty. |
| Cost rule | The organisation's written rule that sets, from the cost of a wrong pass, the counts, shares, samples and audits for a component, and which assumed meanings may stand without a ruling. |
| Release rule | A rule, set by the release approver, that issues any release whose gaps and hazards it covers. |
| Check of the record | The check that decides whether the record's links are complete, and lists the gaps. |
| Whole-system assessment | An entry in the record that says how a component serves the system as a whole, what could go wrong, and what its checks cannot detect. |
| Round of improvement | One cycle of telling the builder of a check which faulty work the check missed, then judging the check's next version on new faulty work. |
| Disclosed faulty work | Faulty work that the builder of a check has been told about. It is still run on later versions of that check and never counts towards its strength. |
