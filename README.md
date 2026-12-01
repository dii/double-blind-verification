# Double-Blind Verification

Acceptance checks the producer never sees, tested on faulty work first. A method, with its evidence, for work produced by people or by agents.

## Why I started this

Classic processes used to build software and firmware were designed for people producing the code and for people reviewing it, with automated, deterministic checks alongside. These processes do not scale well with agents creating more of the output. Agent producers are now cheap and increasingly capable. Agent reviewers are cheap too, but how good they are is an open question, and people cannot read everything that agents now write. Reading faster is not the answer.

The same agents make other things affordable. The full traceability that systems engineering asks for, once too costly to keep outside regulated work, may now be affordable on every project. Nobody has measured that yet. We also have a chance to look at what research says about how people and agents go wrong, and about development processes more broadly, and perhaps to fundamentally change how we work.

This repository is my attempt at a better way to decide whether work can be trusted: a check that the producer cannot see or change, written from what was asked for, with people's time spent where only people can contribute. It is a method in progress. I am testing it on real work, and I will change it when the evidence says I should.

Dawid Oosthuizen, 1 December 2026

## What this is

Double-Blind Verification is a method for deciding whether development work can be trusted. Whoever produces the work never sees the check that decides acceptance. Whoever builds that check works from what was asked for and never sees the work. A check's pass counts only after the check has refused faulty work.

This is version 0.1, of 1 December 2026. It might evolve as further studies are done and the method gets used. Four small studies have run so far, and the results page gives what each one counted and under what conditions.

## Where to start

- [The method, explained](docs/method/overview.md): the way in, about ten minutes.
- [Results](docs/results.md): what four studies counted, their conditions, and what they do not show.
- [The method's documents](docs/README.md): the background, the needs, the non-goals, the requirements, the design and the trace between them.
- [Definitions](docs/definitions.md): every term, once.
- [The studies](studies/): the plan, the report, the briefs and the scripts of each of the four studies. Each study also publishes the result files its counts come from. The checks, the faulty code and the records of each run are not published; each report says which of its figures rest on them.
- [The tools](tools/): the scripts that keep the documents consistent with one another.

## What is still to come

The notes on why each item of the method is as it is are being prepared for publication and will be added. Until then the needs, the requirements and the design stand without them.

## Comments and corrections

This is a request for comments. If you think a requirement is wrong, a claim goes further than its evidence, or a study is misread, please open an issue in this repository and name the file and the sentence. Corrections are welcome.

## Patents

I will not assert any patent claim I hold, now or later, against anyone for practising the method described in this repository.

Dawid Oosthuizen, 1 December 2026

## Licence

The documents in this repository (everything that is not a script) are licensed under the Creative Commons Attribution 4.0 International licence, CC BY 4.0: see [LICENSE](LICENSE). You may copy, adapt and teach them, also commercially, if you give credit to Dawid Oosthuizen and say what you changed. The scripts (the files under `tools/` folders) are licensed under the MIT licence: see [LICENSE-CODE](LICENSE-CODE). Text quoted from other authors stays theirs. The licences cover the text and the code; they do not cover the name.
