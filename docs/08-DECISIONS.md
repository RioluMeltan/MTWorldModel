# 08 — Decisions, risks and provenance

Record a decision with UTC date, caller, reason, affected files and whether a rung changes. The lead resolves category and product scope; a seat can document a question without silently changing the product.

| ID | Decision or open question | Owner | State |
| --- | --- | --- | --- |
| D-01 | Working product is BLACK BOX Lab, an adaptive investigation coach using the synthetic ball board first. | L | provisional; can change before source import |
| D-02 | Target Open Track Student Group. Confirm every team member's eligibility; mixed student/nonstudent teams need organizer clarification. | L | open |
| D-03 | Import a fixed MIT-licensed snapshot of `HACKATHON/MTTWorldModel` into this new repository. Local source HEAD observed 30 Dec: `b81eeaefd29c357015a33dfddcf145f897444ace`; Khepra must verify the exact imported commit and record files/changes. Do not claim the older work was created for this competition. | E | pending R-01 |
| D-04 | Maintain one repo for the new entry, with one branch per rung and separate module ownership. | L | adopted for scaffold |
| D-05 | No human learning-effect claim without a new user check. | All | adopted |
| D-06 | GitHub remote URL for this repository: `https://github.com/RioluMeltan/MTWorldModel`. Separate from prior `MTTWorldModel`. | L | supplied 30 Dec 2026 |
| D-07 | Video format/length beyond organizer's stated video requirement. | I | internal target 2–3 min; organizer rule not known |

## Provenance ledger to complete at R-01 and R-10

| Component or claim | Origin and commit | Reused unchanged / modified / new | Evidence or licence |
| --- | --- | --- | --- |
| Hidden board simulator | `MTTWorldModel`, commit TBD | TBD | MIT; verify licence file at import |
| Belief/selector/ambiguity engine | `MTTWorldModel`, commit TBD | TBD | Existing tests and results are prior work |
| Learner flow and feedback | this repository, commit TBD | new | new demo and usability check |
| Educational outcome claim | none yet | future | human data required |

## Change template

`<UTC> · <caller> · DECISION <ID>: <choice> · because <reason> · affects <files/rungs> · verification <check>`
