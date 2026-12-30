# Proposal claim audit — 30 December 2026

This is a technical and editorial pass on `slides/BLACK-BOX-Lab-proposal.pptx`, not the lead's required R-10 sign-off. The deck has eight slides. PowerPoint opened the rebuilt file; all eight slides were reviewed before the wording change, and slides 2 and 5 were rendered and reviewed again afterward.

| Slide | Claim or content | Evidence checked | Result |
| --- | --- | --- | --- |
| 1 | Prototype summary, team name Barmp, 3 January deadline | Live app; `docs/08-DECISIONS.md` D-10; user-provided organizer notice and `docs/07-SUBMISSION.md` | Prototype description matches the app. Category is deliberately omitted pending eligibility. Deadline should be rechecked with the organizer before sending. |
| 2 | Target learner and lesson; 1,320 possible boards; 27 legal launches | `docs/00-BRIEF.md`; ran `len(enumerate_family()) == 1320` and `len(ProbeSpace().probes()) == 27` using the project code | Counts verified. Replaced an unsupported claim about what learners rarely practise with a description of this lesson's task. |
| 3 | Start, ask, forecast, run, ambiguity, reveal and review | `reports/nonbuilder_walkthrough.md` and its browser screenshots | Both live lesson modes completed in Chrome. This is one reviewer, not evidence of learning impact. |
| 4 | Belief, information-gain recommendation and hidden-state boundary | `lab/session.py`, `tests/test_lab_session.py`, `tools/smoke_lab.py`, `reports/lab_evaluation.md` | Implemented. Boundary checks cover the tested public payloads; no claim of a full security review. |
| 5 | Known indistinguishable pair, zero expected legal-probe gain, extra −45° measurement | `reports/lab_evaluation.md`; live ambiguity walkthrough | Verified for the specified pair in the noiseless model. Text now states that the UI still highlights a tied legal probe while explaining its zero expected gain. The added measurement is outside the current legal learner actions. |
| 6 | 12 synthetic cases: agent 1.000 expected bits, seeded random 0.667, fixed first 0.667; 4/12 strict wins | `reports/lab_evaluation.md` and `reports/lab_evaluation.json` | Numbers and denominator match. The slide states that these are expected information scores, not diagnosis or human-learning results. |
| 7 | Educational use and pilot path | `docs/00-BRIEF.md`, `docs/03-LADDER.md` R-15 | Presented as an intended use and untested pilot. No classroom outcome is claimed. |
| 8 | Prior MIT engine versus new learner layer; team and resources | `docs/11-BASELINE.md`, `LICENSE`, `docs/08-DECISIONS.md`, current code | Prior work is disclosed. Human affiliations, individual contributions and category eligibility still require lead confirmation. |

## Lead decisions still required

- Confirm registration category, every human member's eligibility, affiliations and actual contributions; update slides 1 and 8.
- Review each slide's factual wording and approve the final PPTX. The team name alone is not a full team description.
- Check the organizer's live instructions before sending. Its page was not reachable during this audit; the deadline and submission route in the repo came from the user-provided notice and an earlier review recorded in `docs/07-SUBMISSION.md`.
- Match the final video to the proposal, check the files from a second account, then complete the submission inventory in `docs/07-SUBMISSION.md`.

R-10 and R-13 remain open until those checks are complete.
