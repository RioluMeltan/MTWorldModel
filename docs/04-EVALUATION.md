# 04 — Evaluation and claim ledger

This document defines evidence to collect. The bounded synthetic R-09 checks have now been generated in [the evaluation report](../reports/lab_evaluation.md), with raw per-case values and hashes in [JSON](../reports/lab_evaluation.json). Regenerate with `python -m tools.evaluate_lab`; never hand-edit generated numbers. One nonbuilder completed both live lesson modes ([walkthrough](../reports/nonbuilder_walkthrough.md)); human learning remains unmeasured.

A 2 January R-09 follow-up adds a [larger selector stress check](../reports/stress_evaluation.md) with 150 seeded candidate sets of 4, 8 or 16 worlds and an actual noisy observation after each selected probe. It is reproducible with `python -m tools.evaluate_stress`; raw cases and hashes are in [JSON](../reports/stress_evaluation.json). The learner UI now includes a fixed four-world case; the 8- and 16-world stress cases remain engine checks, not educational-effectiveness evidence. Use realized-gain numbers only with that scope and the stated paired baselines.

| Question | Protocol | Baseline | Failure interpretation |
| --- | --- | --- | --- |
| Does the recommendation use information? | Toy worlds with one discriminating and one nondiscriminating probe; repeat after observation. | Random legal probe and fixed-order probe. | If selected probe cannot distinguish more current possibilities, C1 is false or narrower than stated. |
| Does truth stay hidden? | Inspect session/API payloads, trace replay and UI network responses before reveal. | Explicit reveal payload for comparison. | Any hidden layout in normal payload blocks S1. |
| Are forecasts prospective? | Save forecast before probe execution and compare with observation; test on unseen lesson seeds. | Most-likely-world forecast. | If predictions are computed after observation, the test is invalid. |
| Is ambiguity handled? | Use a known pair equivalent on all legal probes; verify each; test suggested added measurement independently. | Forced single-world answer. | If the added measurement does not split the pair, remove the suggestion. |
| Do students learn? | Small predeclared task: ask learner to choose a probe and explain it, then repeat after the lesson. Record answers and sample size. | Before-lesson answer or an uncoached lesson if feasible. | Without human data, describe the product as a prototype and its learning effect as unverified. |
| Is the interface usable? | One nonbuilder completes a lesson on desktop and phone width, notes dead ends and confusing text. | Task checklist. | Unfinished path blocks S1. |

Report measures relevant to the new learner flow: completion rate, wrong-click/dead-end count, explanation correctness using a predeclared rubric, time to first useful probe, and whether users can restate the ambiguity limit. A tiny sample is formative feedback, not proof of broad educational effectiveness.

The existing `MTTWorldModel/docs/RESULTS.md` evaluates the older simulator and selector on synthetic worlds. It may be cited as **pre-existing technical evidence** with its exact source/limitations. A new Lab evaluation must run from this repo and include the new interaction. The existing resistor results show almost all tested episodes identify the class after one probe; that domain is not a strong initial teaching demo without redesign.

Before submission, I/Rho reconciles every number in the PPT with either a generated report, an official source, or an explicitly labelled planning estimate. L/team lead reviews the final text.
