---
kind: record
status: draft
standing: "A draft of the method's design: how Double-Blind Verification meets its requirements, in seven views. Each view is a diagram and the numbered decisions under it, and each decision names the requirements it serves; the diagrams are part of the design, not an aid beside it. It rests on the requirements approved as version 0.1. It is a draft and binds nothing until the method's author approves it."
---

# Design decisions

<!-- links:start -->
The method: [what it is](README.md) · [explained](overview.md) · [needs](needs.md) · [non-goals](non-goals.md) · [requirements](requirements.md) · **design** · [trace](trace.md) · [definitions](../definitions.md) · [results](../results.md) · [all documents](../README.md)

Views: [0. The method at a glance](#view-0-the-method-at-a-glance) · [1. Who may see and change what](#view-1-who-may-see-and-change-what) · [2. The path of one piece of work](#view-2-the-path-of-one-piece-of-work) · [3. How a check earns trust](#view-3-how-a-check-earns-trust) · [4. Faults, refusals and disputes](#view-4-faults-refusals-and-disputes) · [5. Questions of meaning and a change of intent](#view-5-questions-of-meaning-and-a-change-of-intent) · [6. Where a person is needed](#view-6-where-a-person-is-needed)
<!-- links:end -->

A design decision is a rule for how the method meets its requirements. Each has a number and a title, one or two sentences, and a line naming the requirements it serves (`requirements.md`); three, [D25](decisions.md#d25-release-steps-only-for-release), [D31](decisions.md#d31-one-check-where-the-producers-reading-is-least-shared) and [D58](decisions.md#d58-affected-releases-are-flagged), serve none and are recommendations an organisation may skip; `trace.md` shows the links both ways. The decisions are grouped under seven views. Each view opens with a diagram, and the diagram is part of the design: it shows as one flow what the decisions under it state one at a time. A diagram and its decisions must agree. A diagram shows the main flow, and a decision under it may add a condition or a case the diagram leaves out, but a diagram never shows a step, an order or an outcome that no decision states. Where the two differ, one of them is wrong and is corrected; until then the decision governs.

| View | Shows |
| --- | --- |
| 0 | The method at a glance |
| 1 | Who may see and change what |
| 2 | The path of one piece of work |
| 3 | How a check earns trust |
| 4 | Faults, refusals and disputes |
| 5 | Questions of meaning and a change of intent |
| 6 | Where a person is needed |

In the diagrams a rounded box is a start or an end, a square box is a step and a diamond is a question. Each diagram is Mermaid text in this file, never a picture file. Its first line turns off Mermaid's boxed HTML labels, because a viewer that measures text with other fonts cuts such labels off inside the shapes; plain text labels cannot be cut off. Terms are in `../definitions.md`.

## View 0. The method at a glance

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

1. **Intent.** What the work is for and what it must do, written apart from the work.
2. **The producer and the check.** The producer never sees or changes the check that decides. It gets only verdicts.
3. **Trust in a check.** A check decides only after it has refused faulty work that others made.
4. **Refusals.** A refusal names the requirement failed and what the work did, never the test.
5. **The record.** It shows each pass, how strong its check is, and what nothing checked.
6. **Release.** The release approver, a named person who answers for the release, decides it, or a rule they set decides it.

## View 1. Who may see and change what

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  intent_owner(Intent owner approves the intent)
  builder[Check builder builds a check]
  maker[Maker of faulty implementations writes from the intent]
  producer[Producer builds the work]
  copy_maker[Maker of faulty copies gets intent and work, plants faults]
  check_operator[Check operator runs every check]
  to_builder(Check builder told what its check got wrong)
  to_maker(Maker of faulty implementations gets the refusals of its original)
  to_producer(Producer gets verdicts only)
  record_check[Check of the record lists gaps]
  to_release(Release approver gets passes and gaps)

  intent_owner -->|Intent| builder
  intent_owner -->|Intent| maker
  intent_owner -->|Intent| producer
  producer -->|Work| check_operator
  producer -->|Work, once handed over| copy_maker
  builder -->|Check| check_operator
  maker -->|Faulty implementations| check_operator
  copy_maker -->|Faulty copies| check_operator
  check_operator --> to_builder
  check_operator --> to_maker
  check_operator --> to_producer
  check_operator --> record_check --> to_release
```

1. **Same intent.** Every party that builds gets the same approved intent.
2. **The producer.** It never gets a check or faulty work. It gets verdicts only, in the intent's words.
3. **The two makers of faulty work.** The maker of faulty implementations never sees the work, and gets back only the refusals of its own original. The maker of faulty copies gets a copy of the work once it is handed over. Neither sees a check.
4. **The check builder.** It learns what its check missed or wrongly refused, and of confirmed faults of the work, only as behaviour in the intent's words, and only when it is told.
5. **The release approver.** They get the passes, their strength and the gaps. If they also produce, all of that goes to a party that does not produce, which tells them only whether the release is within their rule ([D4](decisions.md#d4-producing-closes-the-checks-side), [D5](decisions.md#d5-what-the-producer-must-not-learn-goes-elsewhere)).
6. **The full rule.** The table below sets twelve roles against seven parts of the record.

| Role | Intent | Check | Faulty work | Work | Sent out | About check | Rest |
|---|---|---|---|---|---|---|---|
| Intent owner | C¹ | – | –¹⁵ | S | S | S² | A |
| Producer | S | – | – | C | S³ | –¹⁴ | A⁴ |
| Check builder | S | C⁵ | – | – | – | A⁶ | – |
| Maker of faulty implementations | S | – | C⁵ | – | S⁷ | – | A¹³ |
| Maker of faulty copies | S | – | C⁵ | S⁸ | –⁹ | – | A¹⁶ |
| Check operator | S | S | S | S | A | A | S |
| Arbiter | S | S | S¹⁰ | S | A | A | A |
| Requirements reviewer | S | – | – | – | – | A | A |
| Spot-checker | S | – | –¹⁵ | S | S | A | S |
| Release approver | S | – | –¹⁵ | S | S | S² | A |
| Blind relay | S | – | – | – | – | S¹¹ | A¹² |
| Record auditor, or an outsider | S | S | S | S | S | A | A |

The letters mean: S sees, A adds (sees that part and writes new entries), C makes and changes the thing itself (its own intent, check, faulty work or work), and – never. No one changes an entry of the record.

The parts of the record:
- **Faulty work:** faulty implementations and the original each started from; faulty copies; the fault stated for each; faults stated in the work itself, each with the input that shows it.
- **Sent out:** each verdict and dispute outcome with its reason, as sent to a producer or a maker of faulty implementations, all in the intent's words.
- **About the check:** check versions, builders' claims and assumed meanings; results on faulty work, on originals and on the work; whether each stated input showed its fault; counts, strength and error rate by requirement, kind of faulty work and kind of maker; what each check looked at and what none looked at; which passes did not count, and which verdicts rest on unruled meanings; blind spots, ruling reasons, what each builder was told, check changes and audit results.
- **Rest of record:** intent versions, the author's answers, intent checks and approvals; producers' and makers' claims and assumed meanings, the questions and lists put to the intent owner, and rulings; trace links, costs, the cost rule, and the counts and shares set before each run; the whole-system assessment apart from blind spots; changes declared during a run; release decisions and requirements no deciding check covers.

Notes:
1. Whoever writes the intent for them sees the intent only.
2. Only if they neither produce nor direct a producer. Otherwise never.
3. Its own verdicts and rulings only.
4. Its own claims and assumed meanings only.
5. Its own only.
6. Only its own claims, assumed meanings and blind spots, and what it has been told about its own check, in the intent's words.
7. Refusals of its own originals only.
8. Only once the work is handed over.
9. Except in a trial of [R25](requirements.md#r25-what-all-verdicts-together-reveal).
10. Only the piece and statement in dispute, and only then.
11. Counts only.
12. Declared changes, and what each party was given.
13. Its own claims and assumed meanings only.
14. Except which requirements each check covers, which it may be told ([D3](decisions.md#d3-the-producer-works-blind-to-the-check)).
15. Except to state a fault of the work, with the input that shows it ([D50](decisions.md#d50-a-fault-of-the-work-is-run-before-it-counts)). Sees no entry of that part.
16. Its own entries only, such as a claim that it cannot work from a part of the intent.

### D1 Roles, not job titles
Any role may be filled by a person, an agent or an outside party. The system's intent owner and the approver of each release are each a named person.
Serves: [R5](requirements.md#r5-a-person-holds-the-systems-needs), [R35](requirements.md#r35-a-person-answers-for-each-release), [R38](requirements.md#r38-nothing-needed-beyond-the-requirements-for-the-component)

### D2 A party is its rows
Separate parties share no files or memory beyond their rows, and the record shows what each was given. A party that holds several rows meets the limits of each.
Serves: [R13](requirements.md#r13-who-built-each-deciding-check-and-from-what), [R48](requirements.md#r48-faulty-work-not-chosen-by-the-checks-builder), [R49](requirements.md#r49-faulty-work-not-chosen-by-the-producer)

### D3 The producer works blind to the check
The producer may know which requirements a check covers. It runs a check only through the check operator, gets verdicts alone, and no test it wrote enters a deciding check.
Serves: [R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach), [R12](requirements.md#r12-the-deciding-check-built-from-the-intent)

### D4 Producing closes the check's side
A party that produces, or directs a producer, never sees a check, faulty work or what is recorded about a check, whatever other row it holds. The one exception is which requirements each check covers ([D3](decisions.md#d3-the-producer-works-blind-to-the-check)).
Serves: [R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach), [R25](requirements.md#r25-what-all-verdicts-together-reveal), [R57](requirements.md#r57-faults-kept-from-the-producer)

### D5 What the producer must not learn goes elsewhere
Three things go to the release approver: what no check looked at, which passes did not count, and which verdicts rest on unruled meanings. If that person produces, these go to a party that does not produce, which tells the person only whether the release is within their rule.
Serves: [R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach), [R31](requirements.md#r31-gaps-and-hazards-reviewed-before-each-release)

### D6 Builders hear the intent's words, from the check's side
A builder builds from approved intent. It learns of misses, wrong refusals and confirmed faults only as behaviour in the intent's words, written by the check operator.
Serves: [R12](requirements.md#r12-the-deciding-check-built-from-the-intent), [R13](requirements.md#r13-who-built-each-deciding-check-and-from-what), [R56](requirements.md#r56-missed-faults-are-not-new-strength)

### D7 Two kinds of faulty work, from two parties
Faulty implementations come from a party that has never seen the work, and faulty copies from a party that sees it once it is handed over. Neither of these parties produces, builds a check or sees a check.
Serves: [R48](requirements.md#r48-faulty-work-not-chosen-by-the-checks-builder), [R49](requirements.md#r49-faulty-work-not-chosen-by-the-producer)

### D8 An add-only record
No one changes an entry. A correction is a new entry that points to the old one.
Serves: [R33](requirements.md#r33-the-chain-from-release-to-need)

### D9 The intent owner may produce
If so, every question of meaning reaches them in the intent's words with no sign of which party read what, whether it comes from a dispute or from compared meanings. They answer from the intent alone.
Serves: [R26](requirements.md#r26-disputes-open-to-anyone-ruled-by-someone-independent), [R27](requirements.md#r27-what-the-intent-means-decided-by-whoever-holds-the-need)

### D10 The blind relay is fenced
The blind relay sets the parties to work and moves files, by script. It sees only the counts in what is recorded about a check. It never sees the content of a check, faulty work or the work, and never writes what a builder is told.
Serves: [R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach), [R13](requirements.md#r13-who-built-each-deciding-check-and-from-what), [R48](requirements.md#r48-faulty-work-not-chosen-by-the-checks-builder), [R57](requirements.md#r57-faults-kept-from-the-producer)

### D11 Changes during a run are declared first
Any change to a brief, a rule or a count during a run is entered in the record before it is made.
Serves: [R13](requirements.md#r13-who-built-each-deciding-check-and-from-what), [R33](requirements.md#r33-the-chain-from-release-to-need)

### D12 One person needs other parties
If the one person produces, at least seven other parties do the check's side:
- a check builder that never sees the work;
- makers of faulty work of at least two kinds, as [D38](decisions.md#d38-kinds-counted-apart-from-more-than-one-kind-of-maker) asks: a maker of faulty implementations never sees the work, and a maker of faulty copies sees it but no check; one party may fill both maker roles, making its faulty implementations before it first sees the work;
- a check operator, whose writing of refusals needs judgement;
- an arbiter, which sees only what a dispute needs;
- a spot-checker, which tests a sample of verdicts by other means;
- a requirements reviewer, which never sees the work.

Serves: [R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach), [R12](requirements.md#r12-the-deciding-check-built-from-the-intent), [R20](requirements.md#r20-the-error-rate-never-stops-being-measured), [R26](requirements.md#r26-disputes-open-to-anyone-ruled-by-someone-independent), [R48](requirements.md#r48-faulty-work-not-chosen-by-the-checks-builder)

## View 2. The path of one piece of work

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  handed_over(Producer hands over work)
  run_checks[Run existing and deciding checks]
  send[Send verdicts to the producer]
  for_release{Put forward for release?}
  stops(Stops here, verdicts sent, if D25 is followed)
  shown{Strength shown for these versions?}
  show[Show strength first, View 3]
  list_gaps[Check of record lists gaps]
  existing_refused{Existing check refused it?}
  in_rule{Clean and within release rule?}
  approver_issues{Release approver issues it?}
  released(Issued and listed in record)
  held(Held, producer may fix or dispute)

  handed_over --> run_checks --> send --> for_release
  for_release -->|No| stops
  for_release -->|Yes| shown
  shown -->|No| show --> list_gaps
  shown -->|Yes| list_gaps
  list_gaps --> existing_refused
  existing_refused -->|Yes| held
  existing_refused -->|No| in_rule
  in_rule -->|Yes| released
  in_rule -->|No| approver_issues
  approver_issues -->|Yes| released
  approver_issues -->|No| held
```

### D13 One path
All work takes this path, whoever or whatever produced it.
Serves: [R2](requirements.md#r2-one-path-to-acceptance-whoever-produced-the-work)

### D14 Every run names its versions and place
Each verdict records the work, check and intent versions and where the check ran. Checks run on the exact version to be released, so a release is itself a handover.
Serves: [R14](requirements.md#r14-the-released-version-where-it-runs), [R33](requirements.md#r33-the-chain-from-release-to-need)

### D15 Where the work runs is a fact
The organisation records where each release runs. Every difference from where a verdict ran is listed as not covered.
Serves: [R14](requirements.md#r14-the-released-version-where-it-runs), [R23](requirements.md#r23-gaps-listed-for-every-release)

### D16 Existing checks run as the organisation runs them
Existing checks stay a condition of acceptance. The record shows where they and the deciding checks disagree, both ways, and what either passed that later escaped.
Serves: [R39](requirements.md#r39-existing-checks-stay), [R40](requirements.md#r40-existing-practice-measured-against-the-method)

### D17 Any deciding check's refusal refuses
Where more than one deciding check decides a requirement, the work passes that requirement only if every one of them passes it.
Serves: [R63](requirements.md#r63-every-deciding-check-must-pass)

### D18 Runs before handover are counted
The producer may run deciding checks before handover, up to a limit the organisation sets.
Serves: [R25](requirements.md#r25-what-all-verdicts-together-reveal)

### D19 Strength once for each set of check versions
Strength on a requirement is shown before any verdict of a deciding check on it counts, pass or refusal. It is shown again when a deciding check or the intent changes, or when the work changes as far as the cost rule says.
Serves: [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R21](requirements.md#r21-checking-matched-to-cost-never-none)

### D20 When a pass counts
A pass on a requirement counts only when all of these hold:
- the intent version is approved and judged as a whole;
- the part is not ruled unclear;
- every deciding check passes the work, and the verdicts repeat;
- the checks have shown strength together on that requirement, and each is within its wrong-refusal rate;
- no confirmed fault of the work stands on that requirement;
- no verdict rests on a meaning left unruled outside the cost rule, or on a part of the intent that parties read differently and nobody has ruled on.

Any other pass informs. Where it does not count only because strength was not shown, that never means the work is faulty; where a confirmed fault stands, the work has that fault.
Serves: [R4](requirements.md#r4-intent-approved-before-any-verdict-counts), [R9](requirements.md#r9-a-part-ruled-unclear-passes-nothing), [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R30](requirements.md#r30-the-whole-and-what-could-go-wrong-judged-before-first-use), [R42](requirements.md#r42-wrong-refusals-within-their-rate), [R44](requirements.md#r44-a-verdict-that-does-not-repeat-is-not-relied-on), [R59](requirements.md#r59-a-fault-shown-by-running-the-work), [R61](requirements.md#r61-an-assumed-meaning-needs-a-ruling-unless-allowed), [R63](requirements.md#r63-every-deciding-check-must-pass), [R66](requirements.md#r66-a-ruling-where-assumed-meanings-differ)

### D21 Refusals in the intent's words
The check operator writes each refusal from the raw output. It names the requirement failed and what the work did instead, and gives no test case.
Serves: [R24](requirements.md#r24-refusals-that-can-be-acted-on)

### D22 Re-runs by anyone
The check version, the work version and the place are kept, so anyone, an outsider included, can re-run a verdict.
Serves: [R15](requirements.md#r15-verdicts-others-can-re-run)

### D23 A verdict that does not repeat is relied on neither way
It counts against the check, unless the cause is shown to lie in the work, and then the work fails that requirement. Until the cause is shown, the requirement is undecided.
Serves: [R16](requirements.md#r16-a-verdict-that-does-not-repeat), [R44](requirements.md#r44-a-verdict-that-does-not-repeat-is-not-relied-on), [R50](requirements.md#r50-not-repeating-counts-against-the-check), [R51](requirements.md#r51-work-that-does-not-repeat-fails), [R52](requirements.md#r52-undecided-until-the-cause-is-shown)

### D24 A check of the record lists the gaps
Before a release, a check of the record lists:
- the counts, strength and error rate behind each pass;
- every change released without a pass;
- every undecided requirement;
- every verdict that rests on an unruled meaning, with that meaning named;
- every gap that [R23](requirements.md#r23-gaps-listed-for-every-release) names;
- every hazard the whole-system assessment records for the component ([D29](decisions.md#d29-the-whole-judged-once-for-each-intent-version)).

Serves: [R1](requirements.md#r1-trust-readable-from-the-record), [R22](requirements.md#r22-what-each-release-carries-under-the-method-and-without-a-pass), [R23](requirements.md#r23-gaps-listed-for-every-release), [R34](requirements.md#r34-whole-and-not-on-the-writers-word), [R64](requirements.md#r64-unruled-assumed-meanings-shown-in-the-record)

### D25 Release steps only for release
A handover that is not put forward for release stops once its verdicts are sent.
Serves: none; it saves work that no requirement asks for. Recommended; an organisation may skip it.

### D26 R25 is tried, not assumed
In each trial, a maker of faulty copies gets only the verdicts a producer was sent and aims faulty work at passing. A pass is a miss.
Serves: [R25](requirements.md#r25-what-all-verdicts-together-reveal)

## View 3. How a check earns trust

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  approved(Intent approved, whole judged)
  build[Build work, checks and originals, record assumed meanings]
  settle[Settle assumed meanings first, View 5]
  starts[Judge originals, send refusals]
  make[Make faulty work, every requirement]
  run_all[Run every deciding check, with re-runs]
  share_met{Set share refused, each kind?}
  counts(Strength shown, a pass can count)
  improve{Run a round of improvement?}
  not_shown(Strength not shown, pass does not count)

  approved --> build --> settle --> starts --> make --> run_all --> share_met
  share_met -->|Yes| counts
  share_met -->|No| improve
  improve -->|Yes, builder told misses| build
  improve -->|No| not_shown
```

### D27 The author answers a list of questions first
Before a version is approved, its author answers the organisation's list of questions on the edges of the interface. Examples are how input is framed, absent and empty values, limits on digits, and local time against UTC. The list holds questions only, never text to paste into the intent.
Serves: [R3](requirements.md#r3-intent-written-apart-from-the-work), [R6](requirements.md#r6-intent-checked-before-it-is-approved)

### D28 Intent checked before approval
The requirements reviewer records whether the intent version is coherent, complete and conclusive, together with the author's answers. The intent owner keeps the result with the approval.
Serves: [R6](requirements.md#r6-intent-checked-before-it-is-approved)

### D29 The whole judged once for each intent version
Before any check decides, the requirements reviewer records three things: how the component serves the whole, what could go wrong, and what its checks cannot see. Each builder adds its own check's blind spots.
Serves: [R30](requirements.md#r30-the-whole-and-what-could-go-wrong-judged-before-first-use)

### D30 Several deciding checks, strength shown together
More than one deciding check may decide a requirement. Strength is shown on all of them together, so a faulty piece counts as refused if any of them refuses it.
Serves: [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R63](requirements.md#r63-every-deciding-check-must-pass)

### D31 One check where the producer's reading is least shared
Where there is more than one deciding check, at least one is built where the producer's way of reading the intent is least likely to be shared.
Serves: none; it hedges against a shared misreading. Recommended; an organisation may skip it.

### D32 Originals judged first
Each maker of faulty implementations first writes an original program. Every deciding check runs the original and the handed-over work, and the maker gets the refusals of the original in the intent's words before making faults from it. A refusal counts only where the checks pass the piece's original on that requirement.
Serves: [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R41](requirements.md#r41-a-counted-refusal-names-the-fault)

### D33 Faulty work for every requirement
The makers' briefs list every requirement, including those on how the work is built or what it may touch. A check may look at whatever shows the fault, such as the build's own output or what the built work calls, and a pass there counts once a check has refused faulty work there, like any other. Only a requirement that no check can judge at all is listed as one no deciding check covers.
Serves: [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R23](requirements.md#r23-gaps-listed-for-every-release)

### D34 Faulty implementations come from the intent alone
They are made without the work, and they include work that does only some of what was asked.
Serves: [R43](requirements.md#r43-work-that-does-part-of-what-was-asked), [R48](requirements.md#r48-faulty-work-not-chosen-by-the-checks-builder), [R49](requirements.md#r49-faulty-work-not-chosen-by-the-producer)

### D35 Makers of faulty copies state each fault, and the work's own
Each faulty copy carries at least one stated fault, with the requirement it breaks and what it makes the work do. The maker of faulty copies also states any fault the work already has, with an input that shows it (View 4).
Serves: [R41](requirements.md#r41-a-counted-refusal-names-the-fault), [R59](requirements.md#r59-a-fault-shown-by-running-the-work)

### D36 A copy that proves nothing counts for nothing
A copy does not count if it will not build, unless not building is its stated fault. It also does not count if it is refused for a reason other than its stated fault.
Serves: [R41](requirements.md#r41-a-counted-refusal-names-the-fault)

### D37 Each counted refusal is matched to its fault
Every refusal is matched to its fault by requirement, which a machine can do. The check operator, named in the record, matches more closely on a sample the cost rule sizes, and whenever a statement is disputed.
Serves: [R41](requirements.md#r41-a-counted-refusal-names-the-fault)

### D38 Kinds counted apart, from more than one kind of maker
Faulty implementations and faulty copies are never pooled. Each comes from at least two kinds of maker, such as two model families or a person and an agent, and the counts are shown for both.
Serves: [R17](requirements.md#r17-strength-shown-by-faults-refused), [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided)

### D39 Counts and shares set before the run
Before any faulty work is run, the organisation sets, for each requirement and kind, how many pieces there must be and what share must be refused. The number is large enough that one piece does not decide, and the record states the counts behind every pass that counts.
Serves: [R1](requirements.md#r1-trust-readable-from-the-record), [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R21](requirements.md#r21-checking-matched-to-cost-never-none)

### D40 Trial verdicts must repeat
A verdict on faulty work that does not repeat counts as a miss. The cost rule sets how many re-runs there are.
Serves: [R16](requirements.md#r16-a-verdict-that-does-not-repeat), [R50](requirements.md#r50-not-repeating-counts-against-the-check)

### D41 Improvement is optional
After misses, the organisation may run a round of improvement. In it, the builder is told, in the intent's words, what its check let through or wrongly refused.
Serves: [R12](requirements.md#r12-the-deciding-check-built-from-the-intent)

### D42 Told once, then regression only
Faulty work a builder has been told of, confirmed faults of the work included, counts as disclosed: it is run on later versions and never counts as strength. Each new version is judged on faulty work made after the telling, by makers who were never told what any check missed.
Serves: [R48](requirements.md#r48-faulty-work-not-chosen-by-the-checks-builder), [R56](requirements.md#r56-missed-faults-are-not-new-strength)

### D43 Every loop has an exit
Where the checks do not reach the set share on a requirement, after whatever rounds are run, the passes on that requirement are recorded as "strength not shown". This means the checks fell short there, not that the work is faulty.
Serves: [R1](requirements.md#r1-trust-readable-from-the-record), [R23](requirements.md#r23-gaps-listed-for-every-release)

### D44 Cost sets the bar
Anyone the organisation names records what a wrong pass would cost. The written rule turns that cost into counts, shares, samples and audits, and none of these may be none.
Serves: [R20](requirements.md#r20-the-error-rate-never-stops-being-measured), [R21](requirements.md#r21-checking-matched-to-cost-never-none)

### D45 Strength is faults refused, never coverage
A check's strength is the faulty work it has refused, not how much of the work it runs. A check that has refused none is recorded as of unknown strength.
Serves: [R17](requirements.md#r17-strength-shown-by-faults-refused)

## View 4. Faults, refusals and disputes

A refusal the producer accepts is fixed and handed over again (View 2).

**A disputed verdict**

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  disputed(Anyone disputes a verdict)
  weigh[Arbiter weighs it]
  meaning{Turns on what intent means?}
  owner_rules[Intent owner rules on the meaning]
  outcome[Outcome and reason go to producer]
  ruled_wrong{Verdict ruled wrong?}
  stands(Verdict stands)
  count[Count error, flag affected releases under D58]
  over{Check over its wrong-refusal rate?}
  stops_deciding[Check stops deciding that requirement]
  close_now{Close the gap now?}
  change(Change check or intent, show again)
  write_open(Intent owner writes gap into intent)

  disputed --> weigh --> meaning
  meaning -->|Yes| owner_rules --> outcome
  meaning -->|No| outcome
  outcome --> ruled_wrong
  ruled_wrong -->|No| stands
  ruled_wrong -->|Yes| count --> over
  over -->|Yes| stops_deciding --> close_now
  over -->|No| close_now
  close_now -->|Yes| change
  close_now -->|No| write_open
```

**A disputed fault statement**

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  stated(Anyone disputes a fault statement)
  sees[Arbiter sees that piece and its statement]
  wrong{Statement ruled wrong?}
  out(Piece taken out of the counts)
  stays(Piece stays in the counts)

  stated --> sees --> wrong
  wrong -->|Yes| out
  wrong -->|No| stays
```

**A fault of the work found outside the check**

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  found(Someone states a fault, with input)
  run_input[Check operator runs that input]
  seen{Fault seen?}
  noted(Statement recorded, goes no further)
  escape[Count the escaped defect, flag affected releases under D58]
  stop_pass[Pass there stops counting]
  told[Builders told in intent's words]
  add_case[Each deciding check adds a case]
  refusal(Producer gets it as a refusal)

  found --> run_input --> seen
  seen -->|No| noted
  seen -->|Yes| escape --> stop_pass --> told --> add_case --> refusal
```

### D46 Anyone may dispute any verdict
The arbiter, who rules on the dispute, did not produce the work, build the check, make its faulty work or write the verdict.
Serves: [R26](requirements.md#r26-disputes-open-to-anyone-ruled-by-someone-independent)

### D47 A fault statement can be disputed
Only when a statement is disputed does the arbiter see that piece and its statement. A statement ruled wrong takes the piece out of the counts.
Serves: [R26](requirements.md#r26-disputes-open-to-anyone-ruled-by-someone-independent)

### D48 Questions of meaning go to the intent owner
The answer, its reason and who gave it are recorded. The answer is a ruling (View 5).
Serves: [R27](requirements.md#r27-what-the-intent-means-decided-by-whoever-holds-the-need)

### D49 The producer gets the outcome and its reason
Both are given in the intent's words, with nothing of the check.
Serves: [R24](requirements.md#r24-refusals-that-can-be-acted-on)

### D50 A fault of the work is run before it counts
Any party other than the producer that sees the work but not the check, including whoever does an existing review, may state a fault with an input that shows it. The check operator runs that input without the producer, and if the fault is not seen, the statement is recorded and goes no further.
Serves: [R19](requirements.md#r19-wrong-verdicts-counted), [R59](requirements.md#r59-a-fault-shown-by-running-the-work)

### D51 A confirmed fault becomes a refusal through the check
A confirmed fault goes to each deciding check's builder in the intent's words, and the builder adds a case, so the producer learns of it only as that check's refusal. Until then, the pass on that requirement does not count.
Serves: [R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach), [R12](requirements.md#r12-the-deciding-check-built-from-the-intent), [R28](requirements.md#r28-every-wrong-verdict-changes-the-intent-or-the-deciding-check), [R57](requirements.md#r57-faults-kept-from-the-producer), [R59](requirements.md#r59-a-fault-shown-by-running-the-work)

### D52 Every wrong verdict is counted
Every escaped defect, every wrong refusal and every pass on faulty work is recorded against the check version and the work version, however it was found.
Serves: [R19](requirements.md#r19-wrong-verdicts-counted), [R58](requirements.md#r58-a-pass-on-faulty-work-is-a-wrong-verdict)

### D53 Outside evidence in every period
A spot-checker, which is not the producer, the check or its builder, tests a sample of verdicts by other means. Faulty copies of later handovers are run as an audit, and an audit never feeds back into the handover it audits.
Serves: [R20](requirements.md#r20-the-error-rate-never-stops-being-measured)

### D54 Wrong refusals within their rate
Each check version is held to the organisation's rate on each requirement separately. A version above the rate stops deciding that requirement.
Serves: [R42](requirements.md#r42-wrong-refusals-within-their-rate)

### D55 Fixing the work closes nothing
Only a recorded change to the intent or the check closes a wrong verdict. Escaped work is kept for later versions to refuse, and wrongly refused work is kept for them to pass.
Serves: [R28](requirements.md#r28-every-wrong-verdict-changes-the-intent-or-the-deciding-check)

### D56 Or the gap is written down
A confirmed fault of the work always reaches the check. Only two kinds of gap are written into the intent as a non-goal or an open point: one the intent owner chooses to leave open, and one that no check can be made to refuse.
Serves: [R29](requirements.md#r29-a-gap-left-open-is-written-into-the-intent)

### D57 Kept sets go stale
After a change of intent or a gap left open, kept faulty work is retired or stated again, and the record says why.
Serves: [R28](requirements.md#r28-every-wrong-verdict-changes-the-intent-or-the-deciding-check), [R46](requirements.md#r46-after-an-item-of-the-intent-changes)

### D58 Affected releases are flagged
The check of the record lists every release that relied on a check version found wrong, for that release's approver.
Serves: none; it tells the release approver what a found error touches. Recommended; an organisation may skip it.

## View 5. Questions of meaning and a change of intent

**Assumed meanings, rulings and a change of intent**

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  compared(Assumed meanings recorded and compared)
  differ{Parties read it differently?}
  question[Intent owner asked, shown each meaning]
  agreed[Intent owner shown agreed meanings list]
  ruled{Intent owner rules on the meaning?}
  unruled(Stands only where cost rule allows)
  write[Ruling written into the intent]
  any_change(Any other change of intent)
  approve[Check, approve and judge version]
  tell(Parties get the new version)
  hold[Hold everything tracing to the change]
  remake[Remake faulty work where touched]
  rerun(Held verdicts rerun, then count)

  compared --> differ
  differ -->|Yes| question
  differ -->|No| agreed
  question --> ruled
  agreed --> ruled
  ruled -->|Yes| write
  ruled -->|No| unruled
  write --> approve
  any_change --> approve
  approve --> tell
  approve --> hold --> remake --> rerun
```

**A claim that a part of the intent cannot be built from**

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart TD
  claim(Party claims a part cannot be built from)
  other{Another party builds from that part?}
  closed(Claim closed and recorded)
  unclear[Intent owner rules the part unclear]
  nothing(Part passes nothing until revised)

  claim --> other
  other -->|Yes| closed
  other -->|No| unclear --> nothing
```

### D59 A claim stops one part, not the check
A claim that a part of the intent cannot be built from closes in one of two ways: another party builds from that part, or the intent owner rules it unclear. A part ruled unclear passes nothing until it is revised, and every claim, how it closed and who ruled on it are recorded.
Serves: [R7](requirements.md#r7-a-claim-that-intent-cannot-be-built-from), [R8](requirements.md#r8-closing-a-claim-that-intent-cannot-be-built-from), [R9](requirements.md#r9-a-part-ruled-unclear-passes-nothing), [R10](requirements.md#r10-claims-about-the-intent-kept-in-the-record)

### D60 Every builder records its assumed meanings
Every party that builds from the intent records each meaning it had to assume. This means producers, check builders and makers of faulty implementations.
Serves: [R60](requirements.md#r60-assumed-meanings-recorded)

### D61 Assumed meanings compared before faulty work is made
The requirements reviewer compares all the assumed meanings. Where the parties' assumed meanings differ, the intent owner gets a question that lists each meaning, with room for another. The intent owner also gets a list of the meanings the parties agree on, and may overrule any of them.
Serves: [R61](requirements.md#r61-an-assumed-meaning-needs-a-ruling-unless-allowed), [R66](requirements.md#r66-a-ruling-where-assumed-meanings-differ)

### D62 An assumed meaning stands unruled only by the cost rule
A meaning the intent owner neither confirms nor overrules may stand only where the organisation's written cost rule lets it. A meaning on a part that parties read differently never stands unruled. A verdict resting on any other unruled meaning does not count, and the record shows every verdict that rests on an unruled meaning and names that meaning.
Serves: [R61](requirements.md#r61-an-assumed-meaning-needs-a-ruling-unless-allowed), [R64](requirements.md#r64-unruled-assumed-meanings-shown-in-the-record), [R66](requirements.md#r66-a-ruling-where-assumed-meanings-differ)

### D63 Every ruling is written into the intent
Every ruling, whether an answer, a confirmation or an overruling, is a sentence of a new intent version. It names the requirements it touches.
Serves: [R27](requirements.md#r27-what-the-intent-means-decided-by-whoever-holds-the-need), [R62](requirements.md#r62-a-ruling-on-meaning-written-into-the-intent)

### D64 Approved and judged before use
A changed version is checked, approved and judged as a whole before any verdict against it counts.
Serves: [R4](requirements.md#r4-intent-approved-before-any-verdict-counts), [R6](requirements.md#r6-intent-checked-before-it-is-approved), [R30](requirements.md#r30-the-whole-and-what-could-go-wrong-judged-before-first-use)

### D65 Only what traces is held
The check of the record holds every requirement, check and verdict that traces to the change. None of them counts until it again meets what a new item must.
Serves: [R34](requirements.md#r34-whole-and-not-on-the-writers-word), [R46](requirements.md#r46-after-an-item-of-the-intent-changes), [R54](requirements.md#r54-shown-not-stated)

### D66 Parties get the new version
Parties set to work after a change get the new version. Parties already at work are told the changed sentence.
Serves: [R4](requirements.md#r4-intent-approved-before-any-verdict-counts), [R46](requirements.md#r46-after-an-item-of-the-intent-changes)

### D67 A changed need is read through its requirements
The requirements reviewer reads, against the change, each requirement that serves the changed need.
Serves: [R46](requirements.md#r46-after-an-item-of-the-intent-changes)

### D68 A new item is traced both ways first
A new item is linked to its need. It is also either linked to a deciding check or listed as one that no deciding check covers.
Serves: [R23](requirements.md#r23-gaps-listed-for-every-release), [R55](requirements.md#r55-new-items-traced-both-ways)

### D69 A dropped item's verdicts stop counting
The verdicts on a dropped requirement stop counting, and a need left unserved by the drop shows as a gap.
Serves: [R23](requirements.md#r23-gaps-listed-for-every-release), [R46](requirements.md#r46-after-an-item-of-the-intent-changes)

### D70 Faulty work is made again where a change touches
For each requirement a change touches, faulty work is made again from the new version, by makers who were never told what any check missed. Earlier faulty work no longer counts there, even if the check did not change.
Serves: [R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided), [R46](requirements.md#r46-after-an-item-of-the-intent-changes), [R56](requirements.md#r56-missed-faults-are-not-new-strength)

### D71 Held verdicts are re-run
Held verdicts are re-run against the new version, on each work version that a coming release would rely on.
Serves: [R14](requirements.md#r14-the-released-version-where-it-runs), [R46](requirements.md#r46-after-an-item-of-the-intent-changes)

### D72 New non-goals and definitions
Before an intent version that adds or tightens a non-goal is approved, every requirement in it and every check built from the intent is read against that non-goal, each one that goes against it is changed, and the result is recorded with the approval. A changed definition holds every item and check that uses its term until each has been read against the change.
Serves: [R65](requirements.md#r65-requirements-and-checks-read-against-a-new-or-tightened-non-goal), [R53](requirements.md#r53-after-a-definition-changes)

## View 6. Where a person is needed

```mermaid
%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false}}}%%
flowchart LR
  intent_owner(Intent owner)
  release(Release approver)
  approve[Approves the checked intent]
  questions[Picks a meaning for each question]
  agreed[Overrules any agreed meaning]
  dispute[Rules on a disputed meaning]
  unclear[Rules a part of the intent unclear]
  wrong[Closes a gap or leaves it open]
  rule[Sets the release rule]
  issue[Issues or holds outside the rule]

  intent_owner --> approve
  intent_owner --> questions
  intent_owner --> agreed
  intent_owner --> dispute
  intent_owner --> unclear
  intent_owner --> wrong
  release --> rule
  release --> issue
```

The diagram shows who decides what, in no order. The release approver and the system's intent owner are each a named person ([D1](decisions.md#d1-roles-not-job-titles)). A release approver who also produces decides without being shown the gaps ([D5](decisions.md#d5-what-the-producer-must-not-learn-goes-elsewhere)).

### D73 A rule issues only clean work
The release rule may issue a version only if three things hold: no check refused it, nothing is undecided, and the rule covers every gap and every hazard the check of the record lists. Everything else goes to the release approver.
Serves: [R31](requirements.md#r31-gaps-and-hazards-reviewed-before-each-release), [R35](requirements.md#r35-a-person-answers-for-each-release), [R36](requirements.md#r36-a-release-outside-its-rule-goes-to-the-person)

### D74 Never over an existing check
The release approver may issue a release over a deciding check's refusal, or with no pass, and the release then lists that. No one issues a release over an existing check's refusal.
Serves: [R22](requirements.md#r22-what-each-release-carries-under-the-method-and-without-a-pass), [R35](requirements.md#r35-a-person-answers-for-each-release), [R39](requirements.md#r39-existing-checks-stay)

## What the design leaves to each organisation

- Who fills each role, within the rows, and who is each component's intent owner.
- Who writes each intent for its intent owner.
- The list of questions an author answers, and how it grows.
- How many deciding checks there are, and whether, and where, one is built that is least likely to share the producer's reading.
- Whether to follow [D25](decisions.md#d25-release-steps-only-for-release), [D31](decisions.md#d31-one-check-where-the-producers-reading-is-least-shared) and [D58](decisions.md#d58-affected-releases-are-flagged).
- Which kinds of maker make faulty work.
- The cost of a wrong pass for each component, recorded by anyone the organisation names.
- The cost rule: written down, never giving none, and saying which meanings may stand unruled.
- Before each run, for each requirement and kind: the number of pieces, and the share to be refused.
- The wrong-refusal rate for each requirement.
- How far the work must change before strength is shown again.
- Rounds of improvement: none or more.
- How many runs a producer may make before handover.
- How many re-runs a trial verdict needs.
- The matching sample, the verdict sample, the audit and the period. None of these is ever none.
- Who says that no check can judge a requirement at all.
- The release rule: which gaps it covers.
- Where each release runs.
- How parties are fenced, and the scripts that relay between them.
- How, and how often, [R25](requirements.md#r25-what-all-verdicts-together-reveal) is tried.
- Which components come under the method, and in what order.
- Which existing checks to drop, on the [R40](requirements.md#r40-existing-practice-measured-against-the-method) evidence.
- Whether to add a reference it already has.
- Time limits for disputes, claims and questions to the intent owner.

## Known limits and open points


### What the method cannot show or catch

- **Shared misreading:** a meaning every party shares still passes if the intent owner confirms it or the cost rule lets it stand. Outside evidence, disputes and the whole-system assessment show it.
- **Strength is local:** it holds near the named work version. Audits and escaped defects show drift.
- **Refusals can hint:** a refusal after a confirmed fault or a planting can hint at what was probed. Trials of [R25](requirements.md#r25-what-all-verdicts-together-reveal) show it.
- **[R25](requirements.md#r25-what-all-verdicts-together-reveal):** what verdicts reveal is bounded only after the fact.
- **Fault statements:** they rest on the word of the maker of faulty copies, and how hard each fault is goes unrecorded. Escaped defects and audits show it.
- **Hard-to-read work draws shallow faults:** [D36](decisions.md#d36-a-copy-that-proves-nothing-counts-for-nothing) catches only copies that will not build and stray refusals.
- **Faults no check can reach:** a check that never sees the work cannot make some inputs, such as a stored file forged in the work's own format, as the pilot showed. Statements by makers of faulty copies show it.
- **A stated fault not yet run:** it does not stop the pass until its input is run where the work runs. Running it there shows it.
- **Faulty work on how the work is built, or on what it may touch, is untried:** the two such requirements in the second trial got none. A trial shows whether makers can make it.
- **Strict checks leave few eligible pieces:** when originals are refused, the share may be out of reach, as it was on three requirements of the second trial's calendar component. The counts show it.
- **One fault, many requirements:** counts by requirement are rougher than counts by piece. The matching sample shows how rough.
- **More deciding checks, more wrong refusals:** the work faces every check's errors. [R19](requirements.md#r19-wrong-verdicts-counted) counts show it.
- **[R15](requirements.md#r15-verdicts-others-can-re-run):** a place that no longer exists cannot be re-run, and the record says so.
- **Saying no check can judge a requirement:** this rests on one party's word. Disputes and the check of the record show misuse.

### Cost and scale

- **What it costs, and whether it pays:** no study has measured the method's cost against review by people, and that comparison decides whether it pays. By the second trial's private record, on the Claude side alone and at API prices, the producer's model use was under one US dollar for each component, while building the checks and the faulty code cost about 19 US dollars for the firmware component and 28 for the calendar. Scaled to a product of about 2,000 requirements, one full showing of strength would cost thousands of dollars in model use and, at the calendar component's rate of 28 hours of check runs for 20 requirements, about 2,800 hours of check run time; the intent owner's time on the requirements and on questions of meaning is likely the larger cost. Two ways to cut it are not in the design: keeping and reusing faulty implementations, which depend only on the intent, across versions of the code and of the checks; and letting automatic fault injection supply the faulty work for requirements where a wrong pass costs little. Planting faults on real hardware costs more and may not be safe, and faulty implementations cost about as much as producing the work; a trial shows both.
- **Confirming a meaning is a change of intent:** under [D63](decisions.md#d63-every-ruling-is-written-into-the-intent) it holds whatever traces to it, even though no party read it differently. The re-showing cost in the next trial shows the price.
- **The agreed-meanings list takes time from the intent owner:** in the whole second trial, which had no such list, they spent about 20 minutes. A larger trial shows the cost.
- **One person with no agents:** they cannot staff seven parties or two kinds of maker ([R38](requirements.md#r38-nothing-needed-beyond-the-requirements-for-the-component)).

### Who sees what: weak points in the separation

- **Listed meanings may steer the intent owner:** rulings outside the listed meanings show it.
- **The list of questions is general:** it may miss a domain's edges. Claims and rulings show it.
- **The fence on the blind relay rests on scripts:** the record auditor, or an outsider, can read what was relayed.
- **Existing code:** what a maker of faulty copies may see of the code as it was before the work is not decided. [R37](requirements.md#r37-one-component-at-a-time) has no decision.
- **A producer who is also the intent owner:** compared meanings put to them may hint at the check.

### Open tensions in the design and with the requirements

- **A release approver who produces:** a release outside their rule goes to them ([R36](requirements.md#r36-a-release-outside-its-rule-goes-to-the-person)), but [D5](decisions.md#d5-what-the-producer-must-not-learn-goes-elsewhere) keeps the gaps from them, so they cannot review the gaps as [R31](requirements.md#r31-gaps-and-hazards-reviewed-before-each-release) asks. The design does not yet resolve this.
- **[R30](requirements.md#r30-the-whole-and-what-could-go-wrong-judged-before-first-use) lets an agent record what could go wrong:** [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it) asks for people's judgement on it. A person meets [SN6](needs.md#sn6-peoples-judgement-where-only-people-can-give-it) there only through the review before release ([R31](requirements.md#r31-gaps-and-hazards-reviewed-before-each-release)).
- **[R18](requirements.md#r18-strength-shown-for-each-requirement-before-it-is-decided) and [R42](requirements.md#r42-wrong-refusals-within-their-rate) speak of one check version:** the design shows strength on the set of checks and holds each check to its own wrong-refusal rate.
- **[R41](requirements.md#r41-a-counted-refusal-names-the-fault)'s "what that fault made the work do" assumes behaviour:** for a static check or a build check, it is read as what the fault is.
- **[R11](requirements.md#r11-the-deciding-check-out-of-the-producers-reach)'s exceptions do not name a fault of the work found by another party:** [D51](decisions.md#d51-a-confirmed-fault-becomes-a-refusal-through-the-check) reads such a fault as faulty work made from a copy.
- **[R1](requirements.md#r1-trust-readable-from-the-record) and [R17](requirements.md#r17-strength-shown-by-faults-refused) treat strength as one thing:** it is shown near a work version.

## Requirements no decision serves

- **[R37](requirements.md#r37-one-component-at-a-time):** no decision serves it. The views take one component at a time, but nothing has been shown on existing code with partial intent.
