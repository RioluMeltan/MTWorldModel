# R-04 — Cyberport proposal outline (English slides)

**Status:** planning source for R-10, not the submitted file. The lead's confirmation sets the deadline at 3 January 2027, 11:59 PM HKT. The attached contestant briefing accepts PPT/PDF slides (maximum 10 pages and 10 MB) and a video file or online link. See `docs/07-SUBMISSION.md`. Keep student documents and the participant reference outside this repository.

## Proposed deck (8 slides)

| Slide | Heading and message | Official requirement | Evidence/source to put on slide | Status |
| --- | --- | --- | --- | --- |
| 1 | **BLACK BOX Lab: learn to choose the next experiment.** One sentence: an investigation coach helps learners test an unknown system and recognize when the evidence is insufficient. Add team names, affiliations, and roles privately. | Project name, overview, team composition | `docs/00-BRIEF.md`; lead supplies names | Concept ready; team details pending |
| 2 | **Learning problem and user.** Engineering and science learners may run tests that confirm little; the target task is choosing a measurement that eliminates plausible explanations. Show one learner scenario and intended classroom/lab context. | Problem, pain point, use case, target customer, typical workflow | User task in `docs/00-BRIEF.md`; educator/student quote only if actually obtained | User validation pending |
| 3 | **Learner journey.** Start with a sealed synthetic board → choose or ask for a probe → predict an unrun test → observe → update possibilities → explain an unresolved pair → reveal/reflect. One screenshot from the *live* learner build, labelled as a prototype. | User process, functionality and experience | R-06–R-08 running app; local R-11 video | Live flow and screenshots checked; updated video capture pending after the 2 January UI pass |
| 4 | **Agent architecture.** Diagram: public candidate family + legal probes → belief over candidates → expected-information selector → suggested probe and grounded reason → learner decision → simulator observation → belief update. Hidden layout stays in the simulator/session. | Technical architecture, core agent workflow, tool calls, interaction design | `docs/02-CONTRACTS.md`, R-05 tests, R-09 boundary report | Implemented; diagram pending |
| 5 | **Distinctive moment: knows what it cannot know.** Show two explanations with the same normal-probe outcomes. The agent says they remain unresolved, then identifies an additional measurement that would split them, where verified. Do not imply it always finds a unique answer. | Innovation and technical safety | R-07 known pair and independent check; existing BLACK BOX identifiability result labelled prior work | Implemented; current live screenshot on the slide |
| 6 | **Measured evidence.** Show the R-09 follow-up's 150 seeded 4/8/16-world cases: agent 2.504 mean realized bits after one noisy reading, fixed first 1.801, seeded random 1.521. Include seed, sample and the explicit limit that the live learner has up to four candidates while 8/16-world cases test the engine. Keep the earlier two-world and boundary checks in the technical report. | Technical innovation, functionality and safety | `reports/stress_evaluation.md`; `reports/lab_evaluation.md`; `docs/04-EVALUATION.md` | New stress report generated; slide rendered in PowerPoint |
| 7 | **Value and deployment path.** Near term: teaching experiment design in a bounded simulated lesson; potential school/university pilot. State expected learning outcome as a hypothesis until a user check is done. Show how a teacher would use the lesson, and what would be measured in a pilot. | Expected business/social value, measurable impact, implementation path | R-15 pilot plan; any actual user check if completed | Impact unverified; word as plan |
| 8 | **Team, provenance, and next steps.** Show role split; list pre-existing engine and models, new learner workflow, resources/APIs, licence, synthetic-data limit, and next build steps. Add a QR/link only if the live demo can be accessed independently. | Team roles, originality/resource disclosure, previous work, supporting links | `docs/08-DECISIONS.md`, `LICENSE`, final repo/video links | Details pending lead review |

## Visual direction

Use one consistent board visual across slides 1, 3 and 5. Use an architecture diagram rather than a wall of code on slide 4. On slide 6, show only measured numbers with denominators. The video shows the same sequence as slide 3. A judge should understand the user, the agent's action and the honest uncertainty state without reading the old hackathon documentation.

## Claim and evidence check before R-10

- **Official facts:** track/category, submission format and judging weights must link to Cyberport. The current page lists technical innovation and safety 30%, functionality/user experience 25%, scenario fit 25%, and business/social impact 20%.
- **Existing technical work:** cite `MTTWorldModel` commit `b81eeaefd29c357015a33dfddcf145f897444ace` and identify reused source; do not call its synthetic selector results a measurement of student learning.
- **New product claims:** only describe a feature as implemented when R-05–R-09 evidence and the captured video demonstrate it. If time runs out, remove its slide illustration or label it a planned extension.
- **Learning impact:** without consenting learner data, use “aims to help” or “pilot will measure.” Do not claim learning gains.
- **Safety and privacy:** the normal learner API must not disclose hidden truth before reveal; the prototype needs no personal learner data.

## R-10 production checklist

Build the final PPT/PPTX from this outline, insert actual screenshots and results, add team details from the lead, open the exported file, and compare each numeric statement to the generated report or official source. The lead approves the final deck and sends it with the video through the organizer's email process.
