# 00 — Product brief

## Decision and entry

Working title: **BLACK BOX Lab**. The organizer has confirmed team Barmp's registration in the **Open Challenge - Student Stream**. Each member's active-student eligibility still needs a private check. Do not claim entry in a designated Education track. The official competition emphasizes agent architecture, functionality, scenario fit, and business or social impact; see `docs/07-SUBMISSION.md`.

The target user is an introductory science or engineering student learning to choose experiments on an unknown system. The task is to determine what can be inferred from limited observations and choose a useful next measurement. The first lesson uses the existing synthetic ball-board world: a hidden peg, wall and friction location; an experiment launches a ball and returns exit position, speed and flight time. The lesson is a **training environment**, not evidence that the agent diagnoses real devices.

## One complete learner journey

1. A teacher or app selects a hidden board from the bounded public grammar and displays the question: “Which explanation fits, and what should we test next?”
2. The learner selects a launch or asks the agent for a recommendation.
3. The agent ranks legal probes by expected information gain over its current candidate worlds. It gives a short reason grounded in the possible outcomes; it must never invent an answer that its belief calculation does not support.
4. The simulator returns the observation. The agent updates its candidate probabilities. The learner sees which explanations were excluded and why.
5. The learner asks for a prediction of an unrun probe. The prediction is shown before the probe is run.
6. When legal probes cannot distinguish the remaining worlds, the agent says so and suggests an additional measurement where one exists.
7. On reveal, the lesson reports what the learner tried, whether the stated conclusion was supported, and what the next experiment would have been.

## What is reused and what is new

**Existing source:** `HACKATHON/MTTWorldModel` implements the finite board, probabilistic belief, probe selection, identifiability advisor, evaluation and judge-facing demo. It is a separate project with an MIT licence. Reuse requires preserving licence/provenance and disclosing pre-existing work in the contest proposal.

**New work for this entry:** a learner-facing flow, human-versus-agent probe choice, grounded explanations, lesson feedback, and a proposal written for an educational user. A short learner study or usability check is planned, not completed. Copying a simulation does not establish the value of the learning product. New evaluation must test the new interaction.

## Claims to earn

| ID | Claim | Evidence required |
| --- | --- | --- |
| C1 | The agent's next-experiment suggestion is computed from remaining possibilities. | Deterministic fixture where the recommended probe separates worlds and a useless probe does not; displayed reason matches computed ranking. |
| C2 | The learner can investigate without the hidden answer leaking. | Trace and API tests plus human review of the learner view before reveal. |
| C3 | The agent can say when available measurements cannot decide and explain a useful extra measurement. | Known indistinguishable pair and an independently checked additional probe. |
| C4 | The prototype teaches the intended concept. | Small, clearly labelled user check: participants attempt the lesson and explain why a probe was useful. Report sample size and failures. |

Existing BLACK BOX results can support the **method**, but C4 is a new claim and requires new evidence. If no user study is feasible before submission, state the educational benefit as a goal and show the functional prototype only.

## Ship line

One student completes one lesson from hidden setup through reveal, with a real agent recommendation and an explicit uncertainty/ambiguity state. A proposal PPT and video show that flow without claiming real-world diagnostic accuracy. Later levels can add resistor circuits, teacher authoring and richer visual polish.
