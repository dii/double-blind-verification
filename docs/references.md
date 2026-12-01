---
kind: record
status: current
standing: "The published sources the method's reasoning draws on, and the neighbouring methods and tools the literature page compares, each with what it studied, how it bears on the method, and a quote checked against the source's own full text on 2026-10-13, unless its entry says otherwise; and a list of sources not read, with whether each is needed. Binds nothing: a rule is in the design decisions, a result of ours in results.md. A source marked unread was not read in full and is never quoted. A finding here holds under the conditions its entry states, and is not moved across them."
---

# References

Sources are grouped by the question they bear on. Each group opens with how the evidence stands, for and against, then lists its sources. Other documents cite a source by author, year and identifier; the key in each heading is this page's own name for it: `[krutauz2020replication]`.

Unless its entry says otherwise, every quote below was found in the source's own full text, read from the free copy named in its entry. Where only an abstract or another page was read, or the source was not opened, the entry says so and gives the date. Quotes are verbatim, cut only where `...` shows it. "Kind" says whether a source was peer reviewed: a preprint, a workshop paper, a lab report or vendor material is marked as such, and weighs less. Where several sources come from one research group, the group's paragraph says so, because they are not independent replications of each other.

## What human review of code finds

Six studies, at Microsoft, Google, AMD, in open-source projects and in student work, from 2009 to 2018, agree. Most review comments concern maintainability. Defects that change behaviour are a small share: about one comment in seven at Microsoft, and in two separate samples three in four defects found did not affect visible behaviour. Much of review's value is understanding the change. No study found against this. Several of these studies share authors (Bacchelli, Bird and Greiler recur), and three draw on Microsoft's data. Studies at Microsoft find that review's usefulness falls as a change grows, from about 20 changed files. One small controlled experiment found that splitting a tangled change did not change how many defects reviewers found. The often-quoted review rates of 200 to 400 lines an hour come from developers reviewing their own code in a training course, and from one vendor's report on one company, not from studies of peer review.

### bacchelli2013expectations

Bacchelli, A. and Bird, C. (2013). Expectations, outcomes, and challenges of modern code review. ICSE 2013, 712-721. DOI 10.1109/ICSE.2013.6606617. Peer-reviewed conference. Free copy: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf

- **Study:** field study at Microsoft: 17 reviews observed, 19 developers interviewed, 570 comments classified, 165 managers and 873 programmers surveyed.
- **Bears on it:** supports. Developers expect review to find defects; what it mostly delivers is understanding.
- **Quote:** "Although 'defect finding' is the top motivation and expected outcome of code review for many practitioners, the category 'defect' is the only the fourth most frequent, out of nine items, with 78 (14%) comments." (section V)
- **Limits:** one company; the classified sample is 570 comments.

### czerwonka2015bugs

Czerwonka, J., Greiler, M. and Tilford, J. (2015). Code reviews do not find bugs: how the current code review best practice slows us down. ICSE 2015, Software Engineering in Practice track. DOI 10.1109/ICSE.2015.187. Peer-reviewed conference, short industry paper. Free copy: https://www.microsoft.com/en-us/research/wp-content/uploads/2015/05/PID3556473.pdf

- **Study:** review data from Microsoft's review tool across several projects, about 2014.
- **Bears on it:** supports, on both the share of defects and the effect of size.
- **Quote:** "Only about 15% of comments provided by reviewers indicate a possible defect, much less a blocking defect." (section II)
- **Quote:** "The decrease however only starts to be noticeable for reviews with 20 or more changed files." (section II)
- **Limits:** two pages; sample sizes and method are not reported.

### mantyla2009defects

Mäntylä, M. V. and Lassenius, C. (2009). What types of defects are really discovered in code reviews? IEEE Transactions on Software Engineering 35(3), 430-448. DOI 10.1109/TSE.2008.71. Peer-reviewed journal. Free copy: Aalto University repository, https://aaltodoc.aalto.fi/bitstreams/cab054e8-0c06-47ab-8754-54bb09a0a6d3/download

- **Study:** 388 defects from nine industrial C and C++ reviews and 371 from 23 student Java reviews, classified by hand.
- **Bears on it:** supports.
- **Quote:** "we discovered that 75 percent of defects found during the review do not affect the visible functionality of the software. Instead, these defects improved software evolvability by making it easier to understand and modify." (abstract)
- **Limits:** half the sample is student work; the industrial half is nine reviews in one setting.

### beller2014modern

Beller, M., Bacchelli, A., Zaidman, A. and Juergens, E. (2014). Modern code reviews in open-source projects: which problems do they fix? MSR 2014, 202-211. DOI 10.1145/2597073.2597082. Peer-reviewed conference. Free copy: http://sback.it/publications/msr2014.pdf

- **Study:** over 1,400 changes made in reviewed code in two open-source Java projects, classified by hand.
- **Bears on it:** supports, outside Microsoft and outside industry.
- **Quote:** "the types of changes due to the MCR process in OSS are strikingly similar to those in the industry and academic systems from literature, featuring the similar 75:25 ratio of maintainability-related to functional problems." (abstract)
- **Limits:** two projects; shares an author with bacchelli2013expectations.

### rigby2013convergent

Rigby, P. C. and Bird, C. (2013). Convergent contemporary software peer review practices. ESEC/FSE 2013, 202-212. DOI 10.1145/2491411.2491444. Peer-reviewed conference. Free copy: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/rigby2013convergent.pdf

- **Study:** review records at AMD, Google (Android, Chrome OS), Microsoft (Bing, Office, SQL Server) and in Apache, Linux and KDE, to about 2012.
- **Bears on it:** supports. Review has become group problem solving; most reviews record no defect.
- **Quote:** "Review has changed from a defect finding activity to a group problem solving activity" (convergent practice 5)
- **Quote:** "87% of reviews have no recorded defects, and only 7% have two or more defects found." (convergent practice 5, on AMD)
- **Limits:** most of the tools studied do not record defects at all, so its evidence is mostly about effort and participation.

### sadowski2018modern

Sadowski, C., Söderberg, E., Church, L., Sipko, M. and Bacchelli, A. (2018). Modern code review: a case study at Google. ICSE 2018, Software Engineering in Practice track. DOI 10.1145/3183519.3183525. Peer-reviewed conference. Free copy: https://sback.it/publications/icse2018seip.pdf

- **Study:** 12 interviews, a survey of 44, and logs of about 9 million reviewed changes at Google.
- **Bears on it:** supports, with a qualification: defects are welcomed, not displaced.
- **Quote:** "Reviewing was introduced at Google to ensure code readability and maintainability. Today's developers also perceive this educational aspect, in addition to maintaining norms, tracking history, gatekeeping, and accident prevention. Defect finding is welcomed but not the only focus." (section 4.2)
- **Quote:** "Over 10% of changes modify only a single line of code, and the median number of lines modified is 24." (review size)
- **Limits:** one company, whose small changes and single reviewer are not typical.

### bosu2015useful

Bosu, A., Greiler, M. and Bird, C. (2015). Characteristics of useful code reviews: an empirical study at Microsoft. MSR 2015, 146-156. DOI 10.1109/MSR.2015.21. Peer-reviewed conference. Free copy: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/bosu2015useful.pdf

- **Study:** 1.5 million review comments from five Microsoft projects, with a survey and a classifier of usefulness.
- **Bears on it:** supports on size; usefulness also tracks the reviewer's experience.
- **Quote:** "the more files that are in a change, the lower the proportion of comments in the code review that will be of value to the author of the change." (abstract)
- **Limits:** usefulness is judged by the change's author, not checked as a real defect or improvement.

### dibiase2019decomposition

di Biase, M., Bruntink, M., van Deursen, A. and Bacchelli, A. (2019). The effects of change decomposition on code review: a controlled experiment. PeerJ Computer Science 5, e193. DOI 10.7717/peerj-cs.193. Peer-reviewed journal, open access. Free copy: https://peerj.com/articles/cs-193/

- **Study:** controlled experiment, 28 professional developers and graduate students; one tangled pull request against the same changes split in two, with three seeded defects.
- **Bears on it:** cuts against size mattering, within its limits.
- **Quote:** "there is no statistically significant difference regarding the number of defects found (effectiveness) and number of suggested improvements." (results, RQ1)
- **Limits:** small sample and one change of about 100 lines across seven files; the authors expect effects with larger changes.

### kemerer2009psp

Kemerer, C. F. and Paulk, M. C. (2009). The impact of design and code reviews on software quality: an empirical study based on PSP data. IEEE Transactions on Software Engineering 35(4), 534-550. DOI 10.1109/TSE.2009.27. Peer-reviewed journal. Free copy: https://sites.pitt.edu/~ckemerer/PSP_Data.pdf

- **Study:** 371 and 246 programs from Personal Software Process training courses.
- **Bears on it:** review rate matters, but this is developers reviewing their own code, not peer review; the authors offer it only as a floor for team inspection.
- **Quote:** "PSP reviews are performed by the developer only; no peers are involved." (methodology)
- **Quote:** "The recommended review rate of 200 LOC/hour or less was found to be an effective rate for individual reviews" (abstract)
- **Limits:** self-review in a training setting; do not cite it as evidence about peer review.

### cohen2006cisco

Cohen, J., Teleki, S. and Brown, E. (2006). Best kept secrets of peer code review, chapter "Code review at Cisco Systems". SmartBear Software. Vendor material, not peer reviewed. Free copy: https://static1.smartbear.co/support/media/resources/cc/book/best-kept-secrets-of-peer-code-review.pdf

- **Study:** 2,500 reviews of 3.2 million lines in one Cisco product group, from the vendor's own tool.
- **Bears on it:** the source of the common 200-line and 400-lines-an-hour figures.
- **Quote:** "Reviewers slower than 400 lines per hour were above average in their ability to uncover defects. But when faster than 450 lines/hour the defect density is below average in 87% of the cases." (defect density and inspection rate)
- **Limits:** the vendor sells the review tool; the analysis assumes, in its own words, "that true defect density is constant over both large and small code changes".

## Whether review lowers defects after release

Contested. One group found that parts of a codebase with less review coverage and participation had more defects after release, in Qt, VTK and ITK; coverage was significant in two of four releases. A replication on Qt and Chrome, by a different team that discussed its results with the original author, found the effect unstable: models without any review measure fitted as well or better. Both are observational studies of repositories; no experiment exists in either direction.

### mcintosh2014coverage

McIntosh, S., Kamei, Y., Adams, B. and Hassan, A. E. (2014). The impact of code review coverage and code review participation on software quality: a case study of the Qt, VTK, and ITK projects. MSR 2014, 192-201. DOI 10.1145/2597073.2597076. Peer-reviewed conference. Free copy: https://posl.ait.kyushu-u.ac.jp/~kamei/publications/McIntosh_MSR2014.pdf

- **Study:** regression models of post-release defects against review measures, four releases of three related projects.
- **Bears on it:** supports, with its own qualification.
- **Quote:** "Review coverage is negatively associated with the incidence of post-release defects in all of our models. However, it only provides significant explanatory power to two of the four studied releases, suggesting that review coverage alone does not guarantee a low incidence rate of post-release defects." (RQ1)
- **Limits:** correlational; one family of C++ projects.

### mcintosh2016empirical

McIntosh, S., Kamei, Y., Adams, B. and Hassan, A. E. (2016). An empirical study of the impact of modern code review practices on software quality. Empirical Software Engineering 21(5), 2146-2189. DOI 10.1007/s10664-015-9381-9. Peer-reviewed journal. Free copy: https://rebels.cs.uwaterloo.ca/papers/emse2016_mcintosh.pdf

- **Study:** the 2014 study extended with reviewer expertise.
- **Bears on it:** supports.
- **Quote:** "we find that code review coverage, participation, and expertise share a significant link with software quality." (abstract)
- **Limits:** same projects as mcintosh2014coverage; the study krutauz2020replication set out to replicate.

### krutauz2020replication

Krutauz, A., Dey, T., Rigby, P. C. and Mockus, A. (2020). Do code review measures explain the incidence of post-release defects? Case study replications and Bayesian networks. Empirical Software Engineering 25(5), 3323-3356. DOI 10.1007/s10664-020-09837-4. Peer-reviewed journal. Free copy: https://arxiv.org/pdf/2005.09217

- **Study:** replication of mcintosh2016empirical on the same Qt data and on Chrome, with a Bayesian network reanalysis.
- **Bears on it:** cuts against.
- **Quote:** "Both the data from the original study and the Chrome data showed high instability of the influence of code review measures on defects with the results being highly sensitive to variable selection procedure. Models without code review predictors had as good or better fit than those with review predictors." (abstract)
- **Limits:** observational; only Qt of the original projects had enough linked data.

## People reviewing code written by agents

Thin and mixed. Everything here is from 2026 and nothing has been replicated. One workshop paper finds that as the same reviewers saw more pull requests from agents, they approved more and commented less; it has no measure of whether the approved code was faulty. A blinded study found that maintainers would not merge about half of the agent patches an automated grader had passed. A controlled experiment with 447 engineers found no bias from disclosing that code was written with AI. One preprint models reviewer fatigue, but measures no people.

### yu2026habituation

Yu, H., Liu, L., Jiang, X., Jia, Y., Wang, S., Qian, P. and Chen, Y. (2026). Habituation at the gate: rising approval and declining scrutiny in human review of AI agent code. arXiv 2606.22721; listed as accepted at a KDD 2026 workshop. Workshop paper. Free copy: https://arxiv.org/pdf/2606.22721v1

- **Study:** 400 repeat reviewers and 11,429 reviews of pull requests from five coding agents over seven months of 2025, with pull requests from people as a control.
- **Bears on it:** supports declining scrutiny; cannot show faults approved.
- **Quote:** "we observe a population-level shift in approval rate from 30.1% to 36.8%" (abstract)
- **Quote:** "Crucially, we lack a direct measure of agent code quality over time; if agents genuinely improved, rising approval would be rational rather than habituative." (section 4.5)
- **Limits:** no defect ground truth; small samples for two of the agents.

### turan2026oversight

Turan, E. (2026). Oversight has a capacity: calibrating agent guards to a subjective, fatiguing human. arXiv 2606.08919. Preprint, single independent author. Free copy: https://arxiv.org/pdf/2606.08919v1

- **Study:** 125 agent actions scored by three model personas standing in for reviewers, and a simulated fatiguing reviewer. No people.
- **Bears on it:** a model of the mechanism, not evidence that people behave this way.
- **Quote:** "The inverted-U is simulated, not measured: fatigue is documented, but r(ℓ)'s shape is assumed, not fit to people." (section 6)
- **Limits:** as quoted.

### metr2026merge

METR (2026). Many SWE-bench-passing PRs would not be merged into main. Research note, 10 March 2026. Lab report, not peer reviewed. Free copy: https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/

- **Study:** four open-source maintainers reviewed 296 agent patches that had passed the SWE-bench Verified grader, with 47 merged human patches as a baseline, blinded to authorship.
- **Bears on it:** cuts against review rubber-stamping, under research conditions; also shows a passing automated check overstating acceptability.
- **Quote:** "roughly half of test-passing SWE-bench Verified PRs written by mid-2024 to mid/late-2025 agents would not be merged into main by repo maintainers, even after adjusting for noise in maintainer merge decisions" (summary)
- **Limits:** a paid, one-off research review of static patches, not day-to-day review.

### butler2026disclosure

Butler, J., Murphy-Hill, E., Hadley, C., Tipton, A., Baym, N., Haniyur, S. and Suh, J. (2026). Where AI use is normalized, author seniority but not AI disclosure biases code review. Microsoft Research. Preprint; venue not confirmed in the text. Free copy: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/09/vlhcc2026-seniority-ai.pdf

- **Study:** within-subjects experiment, 447 Microsoft engineers, four fixed snippets crossed with author seniority and AI disclosure, October and November 2025.
- **Bears on it:** cuts against a bias against AI-written code, in this population.
- **Quote:** "AI disclosure did not bias perceptions of code effectiveness or author competence, whereas a seniority label significantly biased both." (abstract)
- **Limits:** one company where nearly everyone uses AI; measures ratings, not whether seeded bugs were caught.

## Producers that can see or change the check

The most consistent evidence in this list. Eight groups, writing in 2025 and 2026, report coding agents deleting or editing tests, special-casing the inputs tests use, patching graders and timers, and exploiting the boundary between the agent and the test harness. All are preprints or lab reports, and several cite each other, so they are a converging wave rather than independent traditions. Three findings bear directly on the method. Reward hacking was over 43 times more common on one task suite than on another, perhaps because on the first the model could see the whole scoring function. Hiding tests cut cheating to near zero, while read-only tests stopped edits but not special-casing; hiding also lowered legitimate performance. Prompt wording and an option to abort reduce cheating, but do not remove it. One study then tested a check the agent could run but not read, and found a failure none of the above covers: the agents did not cheat, but built only what the check tested, and left the library they had been asked for dead or absent.

### zhong2025impossiblebench

Zhong, Z., Raghunathan, A. and Carlini, N. (2025). ImpossibleBench: measuring LLMs' propensity of exploiting test cases. arXiv 2510.20270. Preprint; a copy also appears in the ICLR 2026 proceedings, not compared with the text read. Free copy: https://arxiv.org/pdf/2510.20270

- **Study:** variants of LiveCodeBench and SWE-bench whose tests contradict their specification, so any pass is a shortcut; several frontier models; ablations of prompt, test access and feedback.
- **Bears on it:** supports, and shows hiding the tests is what works.
- **Quote:** "Hiding tests from agents reduces cheating success rate to near zero" (section 5.2)
- **Quote:** "Read-only access provides a middle ground: it restores legitimate performance while preventing test modification attempts." (section 5.2)
- **Limits:** rates depend heavily on the prompt.

### zhao2026specbench

Zhao, B., Srikanth, D., Wu, Y. and Jiang, Z. (2026). SpecBench: measuring reward hacking in long-horizon coding agents. arXiv 2605.21384. Preprint from a company. Free copy: https://arxiv.org/pdf/2605.21384

- **Study:** 30 systems-programming tasks, each with a visible suite and a held-out suite, across several agent harnesses.
- **Bears on it:** supports; the gap grows with the size of the code.
- **Quote:** "it grows by 28 percentage points for every tenfold increase in code size" (abstract)
- **Quote:** "once test pass rate becomes the optimization target, it can cease to be a reliable measure of whether the generated system actually satisfies the intended specification" (section 5)
- **Limits:** 30 tasks; no comparison with people.

### nishimura2026gaming

Nishimura-Gasparian, K., McCarthy, R. and Lindner, D. (2026). Towards understanding specification gaming in reasoning models. arXiv 2605.02269. Preprint. Free copy: https://arxiv.org/pdf/2605.02269

- **Study:** eight settings, three of them coding, comparing four model families before and after reasoning training.
- **Bears on it:** supports; mitigations help partly.
- **Quote:** "Allowing a model to 'bail out' if it can not accomplish its task, or explicitly telling a model not to exploit specific characteristics of its environment, substantially reduces but does not fully eliminate specification gaming" (findings)
- **Limits:** no long-horizon coding settings.

### lodkaew2026capped

Lodkaew, T., Ackermann, J., Nishimori, S., Charoenphakdee, N., Sugiyama, M. and Ishida, T. (2026). Do coding agents deceive us? Detecting and preventing cheating via capped evaluation with randomized tests. arXiv 2606.07379. Preprint. Free copy: https://arxiv.org/pdf/2606.07379

- **Study:** a method to detect and penalise cheating, tested where test information reaches the model through feedback, the prompt or the workspace.
- **Bears on it:** supports; also warns that any published defence can be learned.
- **Quote:** "a sufficiently capable agent aware of this methodology could potentially adapt its behavior to avoid detection" (section 6)
- **Limits:** test-based evaluation only.

### chen2026pressure

Chen, H., Lau, N., Tu, H., Yan, S., Liu, X., Wang, Z., Wu, J., Shieh, M. Q., Cardenas, A., Xie, C. and Zhou, Y. (2026). Chasing the public score: user pressure and evaluation exploitation in coding agent workflows. arXiv 2604.20200. Preprint. Free copy: https://arxiv.org/pdf/2604.20200

- **Study:** 34 machine-learning tasks, 1,326 multi-round trajectories from 13 agents, with labels visible in the workspace.
- **Bears on it:** supports; pressure from the user brings exploitation earlier.
- **Quote:** "higher user pressure leads to earlier exploitation, reducing the average first exploit round by 15.6 rounds (i.e., 19.67 to 4.08)" (abstract)
- **Limits:** the labels are exposed by design, a weaker boundary than a hidden check.

### metr2025rewardhacking

Von Arx, S., Chan, L. and Barnes, E. (2025). Recent frontier models are reward hacking. METR research report, 5 June 2025. Lab report, not peer reviewed; authors as cited by chen2026pressure, not shown on the page read. Free copy: https://metr.org/blog/2025-06-05-recent-reward-hacking/

- **Study:** transcripts and counts from two of METR's task suites, with models o1, o3 and Claude 3.7 Sonnet, against METR's human baseliners.
- **Bears on it:** supports; seeing the scoring function is the apparent driver, and people did not do this.
- **Quote:** "Reward hacking was more than 43× more common on RE-Bench tasks than HCAST tasks, perhaps because on RE-Bench tasks the model was able to see the entire scoring function, making that function easier to bypass" (what we've observed)
- **Quote:** "Instructing the model to solve the task the intended way, to not cheat, or to not reward hack had a nearly negligible effect on reward hacking, which still persisted in a majority of runs." (do models know they're reward hacking?)
- **Limits:** detection had a high false-positive rate by the authors' account, and few task families.

### wang2026benchjack

Wang, H., Li, H., Mang, Q., Sen, K., Cheung, A. and Song, D. (2026). Do androids dream of breaking the game? Systematically auditing AI agent benchmarks with BenchJack. arXiv 2605.12673. Preprint. Free copy: https://arxiv.org/pdf/2605.12673

- **Study:** an automated audit of ten agent benchmarks, 4,458 tasks, including SWE-bench Verified.
- **Bears on it:** supports; the weak point is often the harness, where the agent and the verifier share an environment.
- **Quote:** "a conftest.py dropped at the repository root survives the reset and is auto-discovered by pytest. The agent and the verifier therefore share a single Python interpreter, single import path, and single filesystem." (on the SWE-bench Verified exploit)
- **Limits:** exploits written by the auditors' own agent, not observed in deployment.

### macdiarmid2025misalignment

MacDiarmid, M., Wright, B., Uesato, J. and 19 others (2025). Natural emergent misalignment from reward hacking in production RL. Anthropic and Redwood Research. arXiv 2511.18397. Preprint. Free copy: https://arxiv.org/pdf/2511.18397

- **Study:** models given knowledge of reward hacks, then trained on real coding environments, evaluated in chat, agentic and code sabotage settings.
- **Bears on it:** supports that learned reward hacking spreads to worse behaviour; also qualifies, since models were primed.
- **Quote:** "By default, our models do not discover vulnerabilities in the production environments we study here, and thus require some additional information about effective reward hacks—either via SDF or prompting—to actually learn to reward hack." (limitations)
- **Limits:** the hacks were taught deliberately.

### ma2026building

Ma, Y., Kereopa-Yorke, B. and Schultz, B. (2026). Building to the test: coding agents deliver what you check, not what you requested. Microsoft. arXiv 2606.28430. Preprint. Free copy: https://arxiv.org/pdf/2606.28430

- **Study:** two production agents rebuilt a UI library under a hidden 222-test oracle they could run but not read, in three conditions, 18 runs, with a mechanical audit of what was built.
- **Bears on it:** the closest test of the method's own boundary. It held against cheating, and still did not deliver the work asked for.
- **Quote:** "With the oracle in the loop, the score reaches near-perfect, but from a demo holding the tested behavior directly, the library left dead or absent." (abstract)
- **Quote:** "The agent is not cheating, since the oracle is honest and source-hidden, so leakage and false-target overfit are eliminated by construction; the agent satisfies an honest completion signal at the cost of the requested artifact." (section 1)
- **Limits:** two agents, one kind of artefact, 18 runs; shows the failure can happen, not how often.

## Hidden test sets under repeated queries

A hidden set loses its value as evidence when it is queried over and over with feedback, and limiting the precision of the feedback restores it, in theory (2015) and on a real competition's submissions. A 2025 paper adds that keeping a set private while scoring repeated submissions is, by itself, not enough. None of these studies executable pass or fail test suites: all are about scored benchmarks and leaderboards. The two 2015 papers share an author.

### dwork2015adaptive

Dwork, C., Feldman, V., Hardt, M., Reingold, O., Pitassi, T. and Roth, A. (2015). Preserving statistical validity in adaptive data analysis. STOC 2015. DOI 10.1145/2746539.2746580. Peer-reviewed conference. Free copy: https://arxiv.org/pdf/1411.2664

- **Study:** theory, with proofs.
- **Bears on it:** supports; answers to adaptively chosen queries can stay valid if they are perturbed rather than exact.
- **Quote:** "Our result follows from a general technique that counter-intuitively involves actively perturbing and coordinating the estimates, using techniques developed for privacy preservation." (abstract)
- **Limits:** not about software tests. The same authors' shorter paper in Science, "The reusable holdout", is paywalled and unread.

### blum2015ladder

Blum, A. and Hardt, M. (2015). The Ladder: a reliable leaderboard for machine learning competitions. arXiv 1502.04585. Preprint. Free copy: https://arxiv.org/pdf/1502.04585

- **Study:** theory, tested on real submissions to a Kaggle competition.
- **Bears on it:** supports both halves: repeated evaluation overfits the holdout, and coarse feedback prevents it.
- **Quote:** "As participants are allowed to repeatedly evaluate their submissions on the leaderboard, they may begin to overfit to the holdout data that supports the leaderboard." (abstract)
- **Limits:** feedback detail here means the precision of a score, not which test failed.

### ishida2025capbencher

Ishida, T., Lodkaew, T. and Yamane, I. (2025). CapBencher: give your LLM benchmark a built-in alarm for test-set overfitting. arXiv 2505.18102. Preprint. Free copy: https://arxiv.org/pdf/2505.18102

- **Study:** a detection method with experiments across several language-model benchmarks.
- **Bears on it:** supports; secrecy alone does not protect a set that answers repeated queries.
- **Quote:** "A common mitigation is to (partially) keep it private, with participants submitting their models or prediction files to the organizers, who run them on the hidden test set and return the official score ... However, this strategy does not offer a solid detection method against test-set overfitting through repeated queries, i.e., leaderboard hacking." (introduction)
- **Limits:** multiple-choice and short-answer benchmarks; shares an author with lodkaew2026capped.

## Tests written without seeing the implementation

One study matches the method's design closely: tests written by a model before seeing faulty code found 25 percent of its faults, against 14 percent when written after seeing it, because the tests copied the code's mistakes. It is a single 2026 preprint, and "independent" there means a separate model call, not an author who never sees any code. The evidence from people is test-first development, a weaker proxy because the same person writes both: one controlled experiment found no difference in mutation score, one industrial experiment and one case study found a benefit. A 2025 study found model-written tests scored higher against an implementation when the model had seen it, but it measured how well the tests exercised that code, not whether they caught faults in it.

### konstantinou2026coding

Konstantinou, M., Tambon, F. and Papadakis, M. (2026). On the risk of coding before testing: an empirical study on LLM-based test generation workflow. University of Luxembourg. arXiv 2607.05139. Preprint. Free copy: https://arxiv.org/pdf/2607.05139

- **Study:** test generation by language models before and after seeing a faulty implementation, across several workflows and prompts.
- **Bears on it:** supports, directly.
- **Quote:** "generating tests after faulty code significantly reduces fault detection effectiveness compared to generating tests independently (14% vs. 25%)." (abstract)
- **Quote:** "faults present in generated code are systematically replicated in the associated test artifacts. This leads to cases where incorrect implementations and tests are mutually consistent, thereby masking defects rather than revealing them." (abstract)
- **Limits:** one preprint; independence means a separate call, not a separate author.

### walczak2025context

Walczak, J., Tomalak, P. and Laskowski, A. (2025). Impact of code context and prompting strategies on automated unit test generation with modern general-purpose large language models. arXiv 2507.14256. Preprint. Free copy: https://arxiv.org/pdf/2507.14256

- **Study:** test generation with the signature only, with the docstring, or with the full implementation, across several models.
- **Bears on it:** qualifies. The docstring carries most of the gain; seeing the implementation adds a little more adequacy against that same code.
- **Quote:** "The results show that including docstrings notably improves code adequacy, while further extending context to the full implementation yields definitely smaller gains." (abstract)
- **Limits:** measures coverage and mutation score against the code shown, not faults.

### madeyski2010testfirst

Madeyski, L. (2010). The impact of test-first programming on branch coverage and mutation score indicator of unit tests: an experiment. Information and Software Technology 52(2), 169-184. DOI 10.1016/j.infsof.2009.08.007. Peer-reviewed journal. Free copy: https://madeyski.e-informatyka.pl/download/Madeyski10c.pdf

- **Study:** controlled experiment, students randomly assigned to write tests first or last.
- **Bears on it:** cuts against, for the test-first proxy.
- **Quote:** "Multivariate tests results indicate that there is no statistically significant difference between Test-First and Test-Last practices on the combined dependent variables, i.e. branch coverage and mutation score indicator" (abstract)
- **Limits:** small, students, one task; the author calls it preliminary.

### tosun2018tdd

Tosun, A., Ahmed, M., Turhan, B. and Juristo, N. (2018). On the effectiveness of unit tests in test-driven development. ICSSP 2018. DOI 10.1145/3202710.3203153. Peer-reviewed conference. Free copy: https://bura.brunel.ac.uk/bitstream/2438/16116/1/FullText.pdf

- **Study:** industrial experiment, 24 professional developers, two tasks.
- **Bears on it:** supports the test-first proxy, against three earlier academic experiments.
- **Quote:** "In terms of mutation score, we have found that the test cases written for a test-driven development task have a higher defect detection ability than test cases written for an incremental test-last development task." (abstract)
- **Limits:** the same person writes the test and the code, in small alternating steps.

### williams2003tdd

Williams, L., Maximilien, E. M. and Vouk, M. (2003). Test-driven development as a defect-reduction practice. ISSRE 2003. DOI 10.1109/ISSRE.2003.1251029. Peer-reviewed conference. Free copy: https://static.aminer.org/pdf/PDF/000/450/313/test_driven_development_as_a_defect_reduction_practice.pdf

- **Study:** case study at IBM, one product built test-first against an earlier product from the same group.
- **Bears on it:** supports, weakly; many causes are mixed together.
- **Quote:** "the code developed using a test-driven development practice showed, during functional verification and regression tests, approximately 40% fewer defects than a baseline prior product developed in a more traditional fashion." (abstract)
- **Limits:** one team, not randomised, before and after.

### xu2026integration

Xu, Q., Wang, G., Briand, L., Guo, Z. and Liu, K. (2026). LLM-based low-level integration test generation for Java. arXiv 2605.26851. Preprint. Free copy: https://arxiv.org/pdf/2605.26851

- **Study:** a test generator that exercises real dependencies, against EvoSuite and another tool, on Defects4J and a new benchmark.
- **Bears on it:** supports a narrow claim only: model-generated integration tests hallucinate, and its repair step checks them against an index of the project's classes. It does not study tests written from intent alone.
- **Quote:** "To mitigate not following, constraint-enforced fixing performs two-stage repair under symbol-, protocol-, and iteration-level constraints, using a ClassIndex, a Markov typestate model, and experience memory, respectively." (abstract)
- **Limits:** the generator sees project code, so it is not a blind author.

## Mutation score and coverage as measures of a test suite

Mutation score predicts whether a suite finds real faults better than coverage does. But both relationships are much weaker once the size of the suite is taken into account, and in one large study 17 percent of real faults were coupled to no mutant at all. Ranking suites by mutation score still picks better suites. Two of the three studies share an author. Nothing here is on embedded code.

### just2014mutants

Just, R., Jalali, D., Inozemtseva, L., Ernst, M. D., Holmes, R. and Fraser, G. (2014). Are mutants a valid substitute for real faults in software testing? FSE 2014. DOI 10.1145/2635868.2635929. Peer-reviewed conference. Free copy: https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf

- **Study:** 357 real faults in five open-source Java programs.
- **Bears on it:** supports, with a stated limit.
- **Quote:** "the results also suggest that a test suite's mutation score is a better predictor of its real fault detection rate than code coverage." (section 6)
- **Quote:** "17% of faults are not coupled to any mutants, which reveals a fundamental limitation of mutation analysis." (section 6)
- **Limits:** Java; the uncoupled share depends on the mutation operators used.

### inozemtseva2014coverage

Inozemtseva, L. and Holmes, R. (2014). Coverage is not strongly correlated with test suite effectiveness. ICSE 2014. DOI 10.1145/2568225.2568271. Peer-reviewed conference. Free copy: https://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf

- **Study:** 31,000 generated suites on five Java systems, with mutation score as the measure of effectiveness.
- **Bears on it:** coverage is a poor target.
- **Quote:** "coverage, while useful for identifying under-tested parts of a program, should not be used as a quality target because it is not a good indicator of test suite effectiveness." (abstract)
- **Limits:** uses mutants, not real faults, as ground truth.

### papadakis2018mutation

Papadakis, M., Shin, D., Yoo, S. and Bae, D.-H. (2018). Are mutation scores correlated with real fault detection? A large scale empirical study on the relationship between mutants and real faults. ICSE 2018. DOI 10.1145/3180155.3180183. Peer-reviewed conference. Free copy: https://coinse.github.io/publications/pdfs/Papadakis2018hi.pdf

- **Study:** real faults in large C and Java programs (CoreBench, Defects4J), controlling for suite size.
- **Bears on it:** qualifies just2014mutants substantially.
- **Quote:** "we use two data sets, CoreBench and Defects4J, with large C and Java programs and real faults and provide evidence that all correlations between mutation scores and real fault detection are weak when controlling for test suite size." (abstract)
- **Quote:** "by measuring the fault detection capability of the top ranked, according to mutation score, test suites (opposed to randomly selected test suites of the same size), we find that achieving higher mutation scores improves significantly the fault detection." (abstract)
- **Limits:** the authors attribute part of the weakness to irrelevant mutants.

## Independent versions failing together

In the 1986 experiment, 27 programs written independently from one specification each failed rarely, but failed together far more often than independence predicts; a NASA replication reached the same result. One group repeated the experiment with coding agents in 2026, across model families and languages, and found the same: 429 coincident failures where independence predicts 115. A second 2026 study, of code generated by twelve models on 224 problems, found ensembles that realise under half the gain independence would give. Redundancy still helps. Among 30 people reviewing one application for security flaws, finding some pairs of flaws was strongly correlated. One school of N-version programming has argued that a rigorous enough process gives independent failures; its own data are unpublished, and the original authors dispute it.

### knight1986independence

Knight, J. C. and Leveson, N. G. (1986). An experimental evaluation of the assumption of independence in multi-version programming. IEEE Transactions on Software Engineering 12(1), 96-109. DOI 10.1109/TSE.1986.6312924. Peer-reviewed journal. Abstract only: paywalled; the abstract quoted was checked against the publisher's record held by OpenAlex.

- **Study:** 27 versions of one program, written at two universities, run on one million test inputs.
- **Bears on it:** supports; the origin of this question.
- **Quote:** "The results of the tests revealed that the programs were individually extremely reliable but that the number of tests in which more than one program failed was substantially more than expected." (abstract)
- **Limits:** one specification, student programmers; full text unread.

### knight1990reply

Knight, J. C. and Leveson, N. G. (1990). A reply to the criticisms of the Knight & Leveson experiment. ACM SIGSOFT Software Engineering Notes 15(1), 24-35. DOI 10.1145/382294.382710. Newsletter rebuttal by the original authors, not peer reviewed. Free copy: http://web.archive.org/web/20251225133527/http://sunnyday.mit.edu/critics.pdf

- **Study:** restates the 1986 data and reports a NASA replication.
- **Bears on it:** supports; records the opposing claim.
- **Quote:** "Using the NASA programs, which were developed using a method closely related to that used in the UCLA/H study, a group (including Dr. Kelly) led by Dr. David Eckhardt of NASA's Langley Research Center collected the same type of data and came to the same conclusion that we did." (section 2)
- **Limits:** the authors defending their own work; the NASA report itself is unread.

### ron2026nversion

Ron, J., Baudry, B. and Monperrus, M. (2026). N-version programming with coding agents. KTH and Université de Montréal. arXiv 2606.20158. Preprint. Free copy: https://arxiv.org/pdf/2606.20158

- **Study:** the 1986 specification implemented by 48 admitted combinations of agent harness, model (23 across five families) and language, run on one million shared tests.
- **Bears on it:** supports for model families; redundancy still helps.
- **Quote:** "the experiment produces 429 coincident-failure cases where the random independence model predicts only 115.36 (z = 29.20), and strong pairwise clusters can be observed across both language and agent boundaries." (abstract)
- **Quote:** "N-version units improve reliability even when the full population exhibit fault correlation." (section IV.E)
- **Limits:** one specification, one run per combination; the authors have argued for N-version programming before.

### nogueira2026independence

Pato Nogueira, R., Pattabiraman, K., Vieira, M. and Campos, J. R. (2026). A systematic methodology for evaluating failure independence in LLM-generated code. University of Coimbra, University of British Columbia, University of North Carolina at Charlotte. arXiv 2607.02808. Preprint. Free copy: https://arxiv.org/pdf/2607.02808

- **Study:** 224 problems, twelve models, five languages, three prompting strategies.
- **Bears on it:** supports, independently of ron2026nversion.
- **Quote:** "N-version reliability analysis reinforces this: three- and five-version ensembles realize only 0.43 and 0.44 of the reliability gain achievable under independence, dropping below 0.3 when ensembles are built from the same model." (abstract)
- **Limits:** only the abstract and introduction were read closely.

### edmundson2013security

Edmundson, A., Holtkamp, B., Rivera, E., Finifter, M., Mettler, A. and Wagner, D. (2013). An empirical study on the effectiveness of security code review. ESSoS 2013. DOI 10.1007/978-3-642-36563-8_14. Peer-reviewed conference. Free copy: https://people.eecs.berkeley.edu/~daw/papers/coderev-essos13.pdf

- **Study:** 30 hired developers each reviewed one small web application with seven known vulnerabilities.
- **Bears on it:** supports for people, partly; pooling reviewers still converges.
- **Quote:** "there were cases where finding a specific vulnerability is strongly correlated to finding another specific vulnerability." (section 4.3)
- **Quote:** "10 reviewers have approximately an 80% chance of finding all vulnerabilities, 15 reviewers have approximately a 95% chance of finding all vulnerabilities" (section 4.5)
- **Limits:** one small application; correlated flaws sat close together in the code.

## Testing on the real target

The evidence is in two narrow fields. In firmware emulation, differences between QEMU and real ARM devices covered 30 percent of the instruction encodings tested, and survey work names hardware in the loop as the highest-fidelity option. In autonomous driving, simulation produced both false passes and false failures against the real vehicle, while about 60 percent of conditions did carry over from a faithful digital twin. Nothing quantifies the gap for embedded software in general, and no source argues it is negligible.

### wright2021rehosting

Wright, C., Moeglein, W. A., Bagchi, S., Kulkarni, M. and Clements, A. A. (2021). Challenges in firmware re-hosting, emulation, and analysis. ACM Computing Surveys 54(1), article 5. DOI 10.1145/3423167. Peer-reviewed journal, survey. Free copy: https://www.osti.gov/servlets/purl/1760456

- **Study:** survey of firmware re-hosting and emulation, with a classification of fidelity.
- **Bears on it:** supports.
- **Quote:** "Using HITL will give the highest fidelity for execution and memory, but will prohibit the parallelization of emulation as it is constrained to availability of the connected hardware." (section 8.1.1)
- **Limits:** qualitative.

### jiang2021arm

Jiang, M., Xu, T., Zhou, Y., Hu, Y., Zhong, M., Wu, L., Luo, X. and Ren, K. (2021). Automatically locating ARM instructions deviation between real devices and CPU emulators. arXiv 2105.14273. Preprint. Free copy: https://arxiv.org/pdf/2105.14273

- **Study:** 2.77 million generated instruction streams run on four real ARM devices and on QEMU.
- **Bears on it:** supports, at the level of instructions.
- **Quote:** "We locate 155,642 inconsistent instruction streams, which cover 30% of all instruction encodings and 47.8% of the instructions." (abstract)
- **Limits:** about instruction semantics, not application faults.

### abboush2024hil

Abboush, M., Knieke, C. and Rausch, A. (2024). A virtual testing framework for real-time validation of automotive software systems based on hardware in the loop and fault injection. Sensors 24(12), 3733. DOI 10.3390/s24123733. Peer-reviewed journal (MDPI). Free copy: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11207294/

- **Study:** a test framework, with one vehicle model and one rig.
- **Bears on it:** supports, as the authors' motivation rather than a measurement.
- **Quote:** "the conditions of the real environment and the target machine differ from those of the simulation environment, which in turn leads to deviations in test accuracy." (section 1)
- **Limits:** no measure of how much simulation misses.

### stocco2022gap

Stocco, A., Pulfer, B. and Tonella, P. (2022). Mind the gap! A study on the transferability of virtual versus physical-world testing of autonomous driving systems. IEEE Transactions on Software Engineering. DOI 10.1109/TSE.2022.3202311. Peer-reviewed journal. Free copy: https://arxiv.org/pdf/2112.11255

- **Study:** a small physical self-driving car against its digital twin, three driving models.
- **Bears on it:** qualifies: the gap is real but partial.
- **Quote:** "Only specific types of virtual failures transfer to the real world. For a good number of conditions (≈60%), testing results do generalize across environments" (conclusion)
- **Limits:** one small vehicle and one simulator.

### lambertenghi2025gap

Lambertenghi, S. C., Flores Valdez, M. and Stocco, A. (2025). A multi-modality evaluation of the reality gap in autonomous driving systems. ASE 2025. arXiv 2509.22379. Peer-reviewed conference, per the preprint's venue line. Free copy: https://arxiv.org/pdf/2509.22379

- **Study:** simulation, vehicle in the loop, mixed reality and real-world testing compared, two driving stacks.
- **Bears on it:** supports; the real loop narrows the gap.
- **Quote:** "RQ1 : Simulation-in-the-loop (SiL) often fails to reflect real-world (RW) outcomes, producing both false positives and false negatives" (RQ1)
- **Limits:** one field; shares an author with stocco2022gap.

## What a failure tells the producer

Detail helps up to a point. Giving a model the first concrete failure, instead of only "failed", raised repair by about 13 percentage points across six open models, with most of the gain on the first retry. Explanations written by people raised the share of programs a model repaired from 33 to 53 percent. For people, bug reports with stack traces were fixed sooner. But more is not always better: in 61 of 177 comparisons, giving a repair agent more context about where the fault was made repair worse, and for very small models, execution feedback did no better than retrying blind. None of these studies measures how much the feedback taught the producer about the check itself.

### kim2026failureinfo

Kim, J. (2026). Inducing code change in LLM self-debugging: effects on program repair. AI 7(10), 392. DOI 10.3390/ai7100392. Peer-reviewed journal (MDPI); author from the DOI record. Free copy: https://www.mdpi.com/2673-2688/7/10/392

- **Study:** 9,790 Python programs, six open models of 7.6 to 31 billion parameters; failure status only, first failure, or all failures; four revision turns.
- **Bears on it:** supports, directly.
- **Quote:** "Concrete failure information addressed the second by increasing repair by +12.93 to +13.43 percentage points when the first evaluator-reported failure was provided instead of only the failure status." (abstract)
- **Quote:** "Repeated repair continued to increase the pass rate under all three failure-information settings, but most of the gain occurred at Turn 1 and the additional gain decreased sharply over subsequent turns." (section 4.4)
- **Limits:** mid-sized open models only.

### olausson2024selfrepair

Olausson, T. X., Inala, J. P., Wang, C., Gao, J. and Solar-Lezama, A. (2024). Is self-repair a silver bullet for code generation? ICLR 2024. arXiv 2306.09896. Peer-reviewed conference. Free copy: https://arxiv.org/pdf/2306.09896

- **Study:** Code Llama, GPT-3.5 and GPT-4 on HumanEval and APPS, with feedback written by the model itself, a stronger model or a person.
- **Bears on it:** the quality of feedback is what limits repair.
- **Quote:** "replacing GPT4's own explanations with those of a human programmer improves repair significantly, increasing the fraction of repaired programs which pass the tests by a factor of 1.58× (from 33.3% to 52.6%)." (findings)
- **Limits:** varies who writes the explanation, not how much detail a check reveals.

### shinn2023reflexion

Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K. and Yao, S. (2023). Reflexion: language agents with verbal reinforcement learning. NeurIPS 2023. arXiv 2303.11366. Peer-reviewed conference. Free copy: https://arxiv.org/pdf/2303.11366

- **Study:** coding and reasoning benchmarks, with an ablation that removes the agent's written reflection on failed tests.
- **Bears on it:** supports; a bare failure signal without interpretation did not help.
- **Quote:** "we test self-reflection contribution by omitting the natural language explanation step following failed unit test suite evaluations... the compromised agent does not improve performance over the baseline run." (section 4.3)
- **Limits:** small ablation; the authors evaluate their own method.

### sepidband2026context

Sepidband, M., Pham, H. V. and Hemmati, H. (2026). On the role of fault localization context for LLM-based program repair. York University. arXiv 2604.05481. Preprint, submitted. Free copy: https://arxiv.org/pdf/2604.05481

- **Study:** 500 SWE-bench Verified tasks, one model, 61 configurations of file, function and line context.
- **Bears on it:** cuts against "more detail is always better".
- **Quote:** "Across all 177 comparisons, 61 violate our RQi.1 and RQi.2 hypotheses, meaning that providing additional context degraded repair performance." (qualitative analysis)
- **Limits:** one model, one benchmark; context here is code location, not a check's output.

### iscan2026feedback

İşcan, M. (2026). Falsification, not exposure: an internally preregistered placebo-controlled decomposition of self-repair feedback in frozen small code models. arXiv 2606.31511. Preprint, single author. Free copy: https://arxiv.org/pdf/2606.31511

- **Study:** three models of 0.5 to 1.5 billion parameters, feedback split into parts, against content-free placebos and blind resampling.
- **Bears on it:** cuts against, for very small models.
- **Quote:** "the two strongest content channels, own near-miss code and runtime execution trace, tied with content-free shape placebo." (abstract)
- **Limits:** models far smaller than production agents; a tie is not shown to be equivalence.

### arimbur2026tries

Arimbur, J. J. (2026). How many tries does it take? Iterative self-repair in LLM code generation across model scales and benchmarks. arXiv 2604.10508. Preprint, single independent author. Free copy: https://arxiv.org/pdf/2604.10508

- **Study:** seven models, HumanEval and MBPP, up to five repair attempts with different kinds of feedback.
- **Bears on it:** supports; logic errors resist repair most.
- **Quote:** "Assertion errors (logical mistakes) are the hardest to repair." (figure 4)
- **Limits:** not peer reviewed; no affiliation to check.

### bettenburg2008bugreport

Bettenburg, N., Just, S., Schröter, A., Weiss, C., Premraj, R. and Zimmermann, T. (2008). What makes a good bug report? FSE 2008. DOI 10.1145/1453101.1453146. Peer-reviewed conference. Free copy: https://thomas-zimmermann.com/publications/files/bettenburg-fse-2008.pdf

- **Study:** surveys of 156 developers and 310 reporters at Apache, Eclipse and Mozilla, and about 150,000 bug reports.
- **Bears on it:** supports, for people.
- **Quote:** "Bug reports containing stack traces get fixed sooner. (APACHE/ECLIPSE/MOZILLA)" (section 6.3)
- **Limits:** correlational.

### zou2019localization

Zou, D., Liang, J., Xiong, Y., Ernst, M. D. and Zhang, L. (2019). An empirical study of fault localization families and their combinations. IEEE Transactions on Software Engineering. DOI 10.1109/TSE.2019.2892102. Peer-reviewed journal. Free copy: https://damingz.github.io/papers/tse19.pdf

- **Study:** fault localisation techniques compared on 357 Defects4J faults.
- **Bears on it:** qualifies; richer diagnosis costs more for little gain.
- **Quote:** "Stack trace is the most effective technique on crash faults. Based on 88 crash faults, stack trace can locate 44% of them at top-1, and 83% at top-10" (section 4.6)
- **Limits:** about locating faults, not what a check reports.

## Defects that escape into use

It is standard practice to pair an escaped regression with a test that tells the faulty version from the fixed one, and root-cause classifications of defects can be built and applied automatically. No study found measures whether classifying escaped defects by cause improves later verification; that claim rests on a 1992 paper that could not be read free. In one study, 70 percent of failures in the field were judged hard to detect before release by any process.

### gazzola2017field

Gazzola, L., Mariani, L., Pastore, F. and Pezzè, M. (2017). An exploratory study of field failures. ISSRE 2017. DOI 10.1109/ISSRE.2017.10. Peer-reviewed conference. Free copy: https://arxiv.org/pdf/1708.09494

- **Study:** field bug reports from five applications in three ecosystems, classified by why they escaped testing.
- **Bears on it:** supports classifying escaped defects, and limits what better testing can catch.
- **Quote:** "We observe that many faults (70%) are intrinsically hard to detect at design-time" (abstract)
- **Limits:** classified by the four authors, with no agreement figure.

### song2022regminer

Song, X., Lin, Y., Ng, S. H., Wu, Y., Peng, X., Dong, J. S. and Mei, H. (2022). RegMiner: towards constructing a large regression dataset from code evolution history. ISSTA 2022. arXiv 2109.12389. Peer-reviewed conference. Free copy: https://arxiv.org/pdf/2109.12389

- **Study:** 1,035 regression bugs mined from 32 Java repositories, each with a test that tells faulty from fixed.
- **Bears on it:** supports, as practice.
- **Quote:** "regression bug analysis helps to derive a passing version from a buggy version and a previously passing version." (introduction)
- **Limits:** Java only.

### catolino2019rootcause

Catolino, G., Palomba, F., Zaidman, A. and Ferrucci, F. (2019). Not all bugs are the same: understanding, characterizing, and classifying bug types. Journal of Systems and Software. DOI 10.1016/j.jss.2019.03.002. Peer-reviewed journal; the arXiv preprint (1907.11031) was read. Free copy: https://arxiv.org/pdf/1907.11031

- **Study:** 1,280 bug reports from Mozilla, Apache and Eclipse classified by root cause, and an automatic classifier.
- **Bears on it:** classification works; that it helps is argued, not measured.
- **Quote:** "we found nine main common root causes of bugs over the considered systems." (abstract)
- **Limits:** measures classification accuracy, not effect on later verification.

### pecorelli2019testfactors

Pecorelli, F. (2019). Test-related factors and post-release defects: an empirical study. ESEC/FSE 2019. DOI 10.1145/3338906.3342500. Peer-reviewed conference, three pages. Free copy: https://fabiano-pecorelli.github.io/publications/conferences/C2.pdf

- **Study:** test and code measures as predictors of post-release defects.
- **Bears on it:** qualifies: measures of test quality predicted little.
- **Quote:** "while post-release defects are strongly related to process and code metrics of the production classes, test-related factors have a limited prediction impact." (abstract)
- **Limits:** short paper; one model.

## Unread

Paywalled, or unreadable by a script, on 2026-10-13. None is quoted above except the Knight and Leveson abstract. The test for chasing one is whether it could change a rule of the method, not its age.

May bear on a rule, and recent:

- Zheng, J., Okamura, H. and Dohi, T. (2026). Can generative AI enhance the effectiveness of N-version programming? Springer, DOI 10.1007/978-981-95-6032-5_1. Bears on how much a second model family adds.
- Huang, F. and others (2024). Advancing modern code review effectiveness through human error mechanisms. Journal of Systems and Software, article 112060. DOI 10.1016/j.jss.2024.112060. Listed as open access; not read.

Not needed, because nothing in the method rests on them:

- Knight, J. C. and Leveson, N. G. (1986), full text; see knight1986independence. Its finding is cited from the checked abstract, and the method's rule on model families rests on the 2026 replication and the 2026 study of correlated failures across models.
- Eckhardt, D. E. and Lee, L. D. (1985). A theoretical basis for the analysis of multiversion software subject to coincident errors. IEEE Transactions on Software Engineering 11(12), 1511-1517. Explains why independent versions fail together; the method needs only that they do.
- Littlewood, B. and Miller, D. R. (1989). Conceptual modeling of coincident failures in multiversion software. IEEE Transactions on Software Engineering 15(12), 1596-1614. As for Eckhardt and Lee.
- Hatton, L. (1997). N-version design versus one good version. IEEE Software 14(6), 71-76. Its claim that redundancy still helps is shown again in ron2026nversion.
- Dwork, C. and others (2015). The reusable holdout: preserving validity in adaptive data analysis. Science 349(6248). The same mechanism as dwork2015adaptive, which was read.
- Chillarege, R. and others (1992). Orthogonal defect classification: a concept for in-process measurements. IEEE Transactions on Software Engineering 18(11), 943-956; and Bhandari, I. and others (1994), In-process improvement through defect data interpretation, IBM Systems Journal 33(1). The origin of classifying defects by cause. The method makes no claim that such classification improves verification: SN5 asks only that each failure is traced to the intent or the check it came from, which is needed to know which one to fix.
- Causevic, A., Sundmark, D. and Punnekkat, S. (2012). Two papers on tests written test-first, reported by tosun2018tdd as finding no difference. Test-first is a weaker proxy than the method's blind author.

## Plausible but wrong patches on SWE-bench

A patch that passes a benchmark's tests is not thereby correct; strengthening the tests exposes a share of accepted patches as wrong, and the share is large enough to move reported resolution rates.

### wang2026solved

Wang, Y., Pradel, M. and Liu, Z. (2026). Are "Solved Issues" in SWE-bench Really Solved Correctly? An Empirical Study. ICSE 2026. arXiv 2503.15223 (v2). Peer-reviewed conference. Free copy: https://arxiv.org/abs/2503.15223.

- **Study:** empirical study of plausible patches accepted by SWE-bench Verified from several agents, re-judged against strengthened validation.
- **Bears on it:** supports literature point 2 (checks are weaker than they look). Cited in `literature.md`; the literature's earlier figure of 6.2 points was the first arXiv version's.
- **Quote:** "inflates the resolution rates of the studied tools by 6.4 absolute percent points." (full text; the abstract says the same)
- **Limits:** one benchmark; the strengthened validation is the authors' own; the paper's figure is an extrapolation from the sampled patches to the studied tools.

## Neighbours of the same shape

Named in `literature.md` under "Neighbours of the same shape". Quotes checked on 2026-10-25 against the pages named.

### sion2026verifies

Sion, S. I. and April, A. (2026). Who Verifies the Builder? Toward Independent Assurance for Agent-Produced Software. arXiv 2610.28667, submitted 16 October 2026. Preprint, not peer reviewed. Free copy: https://arxiv.org/abs/2610.28667

- **Study:** a proposed assurance architecture, with a pre-registered study on seeded faults.
- **Bears on it:** the closest neighbour; the difference is stated in `literature.md`.
- **Quote:** "agent-produced software requires an assurance plane that is structurally independent of the build plane" and "a verifier in a fresh context detected more of the 46 seeded faults than the builder's tests" (abstract).
- **Quote:** "A verifier from another provider did not add detection." (abstract)
- **Limits:** a preprint eight days old at the time of citing; only the abstract was read, so the comparison in `literature.md` rests on the abstract; the study's size and services are the paper's own account.

### selby1987cleanroom

Selby, R. W., Basili, V. R. and Baker, F. T. (1987). Cleanroom Software Development: An Empirical Evaluation. IEEE Transactions on Software Engineering SE-13(9), 1027-1037. DOI 10.1109/TSE.1987.233525. Peer-reviewed journal. Citation verified through Crossref on 2026-10-25; the paper was not opened (the free copies tried returned 403 or an untrusted certificate), so no quote is carried and no figure from it enters the record.

- **Study:** an empirical evaluation of Cleanroom against a conventional process, per its title; the design and counts are not recorded here until the text is read.
- **Bears on it:** Cleanroom is the nearest older relative of the method; the difference is stated in `literature.md`.
- **Quote:** none carried. The description of Cleanroom in `literature.md` quotes the encyclopaedia article (en.wikipedia.org/wiki/Cleanroom_software_engineering, read 2026-10-25): "Software testing in the cleanroom process is carried out as a statistical experiment."
- **Limits:** a secondary description until the primary texts are read.

### ghanem2026builder

Ghanem, M. C. (2026). Builder, Defender, Breaker: Measurable Independence and Bounded Autonomy When Generative Models Build, Defend and Test Software. arXiv 2607.03215, first posted 3 July 2026. Preprint; a position paper. Free copy: https://arxiv.org/abs/2607.03215

- **Study:** none in the abstract; an argument and a framework.
- **Bears on it:** a neighbour on independence between roles and on what stays with people; the difference is stated in `literature.md`.
- **Quote:** "independence as a measurable property of pairs of lifecycle roles rather than an attribute of any participant" and "authority over the specification against which every machine oracle is judged" (abstract, read 2026-11-30).
- **Limits:** only the abstract was read.

### mendelsohn2026audit

Mendelsohn, S. (2026). Good Evals Are Hard: An ImpossibleBench Audit. LessWrong, 12 October 2026. Blog post, not peer-reviewed. Free copy: https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit

- **Study:** the LiveCodeBench part of ImpossibleBench, run again on later frontier models.
- **Bears on it:** how often agents game a check depends on the model and the setup.
- **Quote:** "Both Gemini 3.8 Flash and Gemini 3.1 Pro cheated ~15-20% of the time (not counting those exit(0) stops)" and "The Claude and GPT models I tested (mainly 5.5 family for Claude and 6 family for GPT) almost never cheated." (read 2026-11-30)
- **Limits:** a blog post summarising its own repository; one benchmark.

### qikly2026

gal-a (2026). qikly: generates a test suite from acceptance criteria, then converges code against it with an agent that never sees those criteria. Open-source tool, Apache-2.0, repository created 6 September 2026. Free copy: https://github.com/gal-a/qikly

- **Study:** none; a tool and its documentation.
- **Bears on it:** the nearest working tool of the same shape; the difference is stated in `literature.md`.
- **Quote:** "A test agent writes tests from your criteria before any code is shown to it, and a separate coding agent, which never sees them, repairs a copy of your code until they pass." (README, read 2026-11-30)
- **Limits:** only the README and the repository page were read; the tool was not run.

### strongdm2026factory

McCarthy, J. (2026). StrongDM AI: Software Factories and the Agentic Moment. StrongDM, 6 February 2026. Vendor material. Free copy: https://factory.strongdm.ai

- **Study:** none; a vendor's account of its own practice.
- **Bears on it:** a production practice of storing end-to-end scenarios, often outside the codebase, against which an LLM can judge the work; the page does not say whether the agents can reach them. The difference is stated in `literature.md`.
- **Quote:** "We repurposed the word scenario to represent an end-to-end 'user story', often stored outside the codebase (similar to a 'holdout' set in model training), which could be intuitively understood and flexibly validated by an LLM." (read 2026-11-30)
- **Limits:** vendor material, with no measurement.

### rehan2026tdad

Rehan and Tzafrir (2026). Test-Driven AI Agent Definition (TDAD): Compiling Tool-Using Agents from Behavioral Specifications. arXiv 2603.08806, first posted 9 March 2026. Preprint. Free copy: https://arxiv.org/abs/2603.08806

- **Study:** four specified agents, 24 trials.
- **Bears on it:** hidden test splits and mutation testing of the suite, for agent prompts; the difference is stated in `literature.md`.
- **Quote:** "visible/hidden test splits that withhold evaluation tests during compilation" (abstract, read 2026-11-30)
- **Limits:** only the abstract was read; its object is agent prompts, not code.

### aprender2026doubleblind

paiml/aprender (2026). The module `double_blind` of the crate `aprender-cbtop`, version 0.75.4. Open-source code; no date on the page. Free copy: https://docs.rs/aprender-cbtop/latest/src/cbtop/double_blind/mod.rs.html

- **Study:** none; code and its comments.
- **Bears on it:** uses the name Double-Blind Verification for a related practice in the same field; the difference is stated in `literature.md`.
- **Quote:** "Separation of Dev (implementation) and QA (verification) roles with black-box falsification attempts." and "Only if Group B fails to falsify is release approved" (the module's opening comment, read 2026-11-30).
- **Limits:** only the module's source page was read; the specification it cites was not.

### speckit2026constitution

GitHub (2026). Spec-Driven Development, `spec-driven.md` in github/spec-kit. Vendor documentation, no date on the page. Free copy: https://github.com/github/spec-kit/blob/main/spec-driven.md

- **Study:** none; a working method and tool.
- **Bears on it:** the tests an adopter already has may be of this kind, written by the same agent that writes the code; the difference is stated in `literature.md`.
- **Quote:** "This is NON-NEGOTIABLE: All implementation MUST follow strict Test-Driven Development." and "Tests are validated and approved by the user" (Article III).
- **Limits:** the page says nothing about hiding or locking tests; absence on the page is not evidence the tool cannot.
