# 03 — Rung ladder

**STATE:** `STAGE 2 OPEN · S1 lesson gate complete; registration confirmed, student eligibility check pending · submission target 2 Jan 2027 · organizer deadline 3 Jan 2027`

Only work in the open stage, except independent documentation rungs marked `parallel`. Read `docs/05-WORKFLOW.md` before changing a status. `[ ]` todo, `[~]` claimed, `[x]` accepted, `[!]` cut by lead. Rungs above the submission line are optional and never delay delivery. Estimates are planning guesses, not promises.

Lead registration R-00 stays actionable across engineering stages until complete; it is not a prerequisite for code work.

**Gate S0:** source baseline is licensed, reproducible and integrated; the new contract fixture runs. **Gate S1:** a learner completes a real lesson end to end. **Gate S2:** proposal and video show the actual build, all claims have evidence/limits, and the lead can submit. If a gate fails near deadline, reduce scope and disclose the limit; do not mark it passed.

## Stage 0 — acquire and freeze the foundation (30 Dec)

| ID | Rung | Owner | Deps | Acceptance evidence | Est | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R-00 | Registration and team eligibility | L | — | Lead completes official online form, privately records confirmation status and planned category; verifies all team members fit category. Application ID never enters repo. | immediate | [~] |
| R-01 | Source baseline import | E | — | Bring the chosen, fixed snapshot of `MTTWorldModel` into this repo with MIT licence, commit/hash and provenance recorded in `docs/08-DECISIONS.md`; install and run its relevant engine tests; record exact command and result. No `.git`, secret or old submission artifact copied. | 2–4 h | [x] |
| R-02 | Lesson contract and fixture | E | R-01 | Python/API shapes implement `docs/02-CONTRACTS.md`; one fixed lesson fixture yields legal probes, a recommendation, an observation and reveal; boundary test shows standard responses have no hidden layout. | 2–4 h | [x] |
| R-03 | Learner flow wireframe | P | — | One clickable or static page mock covers start, choose probe, ask agent, prediction, unresolved state and reveal; checked at 375 px and desktop width; uses fixture data, no fake inference claim. | 2–4 h | [x] |
| R-04 | Proposal outline | I | parallel | PPT outline maps each official content requirement to a slide and evidence source; marks unverified claims as pending; team names and ID left private. | 1–2 h | [x] |

**S0 evidence:** R-01 and R-02 accepted; R-03 can proceed in parallel. Do not require the application ID to write code.

## Stage 1 — complete usable lesson (31 Dec–1 Jan)

| ID | Rung | Owner | Deps | Acceptance evidence | Est | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R-05 | Agent recommendation and explanation | E | R-02 | On a two-world fixture, the informative legal probe outranks a noninformative one; displayed score is computed from current belief; after an observation the recommendation can change; tie wording is truthful. | 3–5 h | [x] |
| R-06 | Live learner UI | P | R-02, R-03 | A learner can start, choose a probe, ask the agent, run a probe and see alternatives update using the live API. Browser check covers small and desktop view; no truth revealed in network payload before reveal. | 4–6 h | [x] |
| R-07 | Prediction, ambiguity and reveal | E | R-05 | Forecast of an unrun probe is saved/displayed before its observation; known ambiguous pair is labelled unresolved; extra-measurement suggestion passes independent simulator check; explicit reveal ends lesson. | 3–5 h | [x] |
| R-08 | Lesson feedback and end screen | P | R-06, R-07 | End screen reports learner probe sequence, agent recommendation at each step, supported conclusion, and uncertainty without inventing a grade or learning gain. One complete session works without manual API calls. | 2–4 h | [x] |
| R-09 | New-product evaluation | E | R-07 | Generate a saved report from fixed seed, stated sample and commands: boundary checks, recommendation-versus-baseline measurement and ambiguous-case check. State any missing human learning check explicitly. | 2–4 h | [x] |

**S1 evidence:** R-05 through R-08 accepted on the same integrated commit; a nonbuilder completed both live lesson modes in Chrome (`reports/nonbuilder_walkthrough.md`). The bounded technical report is in `reports/lab_evaluation.md`.

## Stage 2 — submission package (1–2 Jan; freeze on 2 Jan)

| ID | Rung | Owner | Deps | Acceptance evidence | Est | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R-10 | PPT proposal | I | R-04, R-08 | PPT/PPTX in Chinese or English covers project/team, pain point and learner, agent architecture/tool flow, novelty, expected value, limitations and old/new work disclosure; lead reviews every factual claim. | 3–5 h | [~] |
| R-11 | Video storyboard and capture support | P | R-08 | `docs/06-DEMO.md` matches the running UI; record a clean walkthrough or provide capture instructions to lead; video has visible recommendation, probe outcome, ambiguity and reveal; playback checked. | 2–4 h | [x] |
| R-12 | Reproducible package | E | R-09 | Fresh-clone instructions run the lesson and checks; final commit/hash, dependencies and report command recorded; no secrets; external demo link tested if one is offered. | 1–3 h | [x] |
| R-13 | Editorial and submission review | I | R-10, R-11, R-12, R-21 | PPT, video, repo and official submission email inventory agree; no unsupported field-accuracy or teaching-effectiveness claim; lead signs checklist in `progress/lead.md` without private identifiers. | 1–2 h | [ ] |
| R-21 | UI validation and improvement pass (scope: `lab/ui/**` presentation-only, lead-assigned to I) | I | R-08, R-12 | Walk the live lesson at 375 px and 1280 px in both modes (start → ask → forecast → run → ambiguity → reveal → review): every state reachable with a visible focus ring, legible text, no console error, no hidden-layout field in any pre-reveal response. Findings and before/after screenshots in `reports/ui_validation.md`. Implement only bounded presentation fixes in `lab/ui/index.html` (logic or API changes go to Forge/Khepra). Re-run `tests/test_lab_session.py`, `tools/smoke_lab.py` and the browser walkthrough; refresh `slides/assets/` screenshots; re-record with `demo/record_demo.py` if a screen in the video changed. | 1–2 h | [x] |
| R-22 | Four-board, two-launch lesson pass | C | R-08, R-09 | A fixed four-candidate lesson updates from 2.00 to 1.00 to 0.00 bits across two advised launches at seed 0; each forecast precedes its reading; no ordinary response leaks the hidden layout. Session, HTTP and 375/1280 px browser checks pass. Deck and video show this actual path; benchmark claims retain their synthetic scope. | 3–5 h | [~] |
| R-14 | Email delivery | L | R-00, R-13 | Lead emails materials with official application-ID subject to organizer before 3 Jan 2027, retains sent message and checks attachment/link access privately. Record only `submitted` and time in repo. | immediate | [ ] |

**S2 / ship line:** R-10 through R-14 plus R-21 complete; the product is demonstrable and the organizer has the package. Registration and email delivery are human actions, not agent claims. (R-21 was added by the lead on 30 Dec; IDs are permanent and the stage decides where a rung runs.)

## Stage 3 — if shortlisted (late Jan–Feb)

These rungs open only on a lead decision after submission. They are a queue, not part of the 3 January package.

| ID | Rung | Owner | Deps | Acceptance evidence | Est | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R-15 | Human learning check | I | S2 | Five or more consenting learners complete a short task before/after using the coach; protocol, denominator, raw anonymized answers and limitations reported. No causal claim from a tiny convenience sample. | L | [ ] |
| R-16 | Harder circuit lesson | E | S2 | New candidate family contains cases not solved by every first probe; deterministic solver and agent comparisons pass on held-out circuits. | XL | [ ] |
| R-17 | Teacher authoring | P | R-16 | Teacher can select a bounded lesson, set objective and export a learner link without editing code; public/private state separation checked. | L | [ ] |
| R-18 | Decision-aware coaching | E | R-15 | Agent chooses probes for a specified learning/diagnosis decision, with a clear cost model and measured advantage over information-only selection. | XL | [ ] |
| R-19 | Accessibility and localisation | P | S2 | Keyboard-only lesson, screen reader labels, contrast review, Chinese/English text and complete manual check. | L | [ ] |
| R-20 | Hosted class pilot | L | R-15, R-17 | Consent, privacy plan, teacher sign-off, uptime and feedback log exist before any classroom claim. | XL | [ ] |

## Parking — ideas without a rung

LLM narration, real-world utility diagnosis, automated grading, 3D spectacle, adaptive curriculum and mobile app. Promote one only after S2 and give it an owner, dependency, acceptance check and reason it matters to the user.
