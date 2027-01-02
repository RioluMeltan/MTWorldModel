# Proposal claim audit — 30–31 December 2026

This is a technical and editorial pass on `slides/BLACK-BOX-Lab-proposal.pptx`, not the lead's required R-10 sign-off. The deck has eight slides and remains below the briefing's 10-page/10 MB limit. On 31 December, a visual redesign reduced dense copy, enlarged the live screenshots, made the three-value comparison directly scannable, and replaced the small provenance table with readable sections. On 2 January, the cover gained original conceptual artwork and slides 3 and 5 gained readable crops of actual app messages. The captures were refreshed again for the four-board lesson; slides 2, 3 and 6 were rendered through PowerPoint. Slide 6 uses the larger realized-gain check. The PPTX is 810,876 bytes. Titles, body text, diagrams and comparison bars remain editable; the conceptual cover art and live screenshots are images.

| Slide | Claim or content | Evidence checked | Result |
| --- | --- | --- | --- |
| 1 | Prototype summary, team name Barmp, Open Challenge Student Stream, 3 January deadline | Live app; organizer confirmation provided by the lead; `docs/08-DECISIONS.md` D-02 and D-10 | Prototype description matches the app. Registration category and 11:59 PM HKT deadline are confirmed by the organizer email; each member's eligibility remains to be checked. The cover image is clearly labelled a concept illustration. |
| 2 | Target learner and lesson; 1,320 possible boards; 27 legal launches | `docs/00-BRIEF.md`; ran `len(enumerate_family()) == 1320` and `len(ProbeSpace().probes()) == 27` using the project code | Counts verified. Replaced an unsupported claim about what learners rarely practise with a description of this lesson's task. |
| 3 | Start, ask, forecast, run, ambiguity, reveal and review | `reports/nonbuilder_walkthrough.md`, `reports/ui_validation.md` and live browser screenshots | Both live lesson modes completed in Chrome. The current detail crop makes the saved forecast, uncertainty change and review readable. This is a functional walkthrough, not evidence of learning impact. |
| 4 | Belief, information-gain recommendation and hidden-state boundary | `lab/session.py`, `tests/test_lab_session.py`, `tools/smoke_lab.py`, `reports/lab_evaluation.md` | Implemented. Boundary checks cover the tested public payloads; no claim of a full security review. |
| 5 | Known indistinguishable pair, zero expected legal-probe gain, extra −45° measurement | `reports/lab_evaluation.md`; live ambiguity walkthrough | Verified for the specified pair in the noiseless model. The refreshed live agent response visibly compares two zero-gain legal choices and explains the limit. The added measurement is outside the current legal learner actions. |
| 6 | 150 synthetic cases: agent 2.504 realized bits, fixed first 1.801, seeded random 1.521; 85 wins, 53 ties and 12 losses versus random | `reports/stress_evaluation.md` and `reports/stress_evaluation.json` | Numbers and denominator match. The editable bars use a shared zero-to-three-bit scale and direct value labels. This measures one noisy reading on 4/8/16-world engine cases. The live learner has up to four candidates; 8/16-world cases remain engine-only. Diagnosis and learning outcomes remain unmeasured. |
| 7 | Educational use and pilot path | `docs/00-BRIEF.md`, `docs/03-LADDER.md` R-15 | Presented as an intended use and untested pilot. No classroom outcome is claimed. |
| 8 | Prior MIT engine versus new learner layer; team and resources | `docs/11-BASELINE.md`, `LICENSE`, `docs/08-DECISIONS.md`, current code | Prior work is disclosed. Agent seat aliases were removed from the human-team panel; AI tools are labelled separately. Human names, affiliations, individual contributions and category eligibility still require lead confirmation. |

## Lead decisions still required

- Verify every human member's active-student eligibility, affiliations and actual contributions; update slides 1 and 8.
- Review each slide's factual wording and approve the final PPTX. The team name alone is not a full team description.
- Check the organizer's live instructions before sending. The lead's later confirmation email specifies the deadline and Student Stream category; the attached contestant briefing deck specifies the proposal and video formats. The live organizer page was not reachable during the earlier audit.
- Match the final video to the proposal, check the files from a second account, then complete the submission inventory in `docs/07-SUBMISSION.md`.

R-10 and R-13 remain open until those checks are complete.
## Four-board extension, 2 January 2027

Slide 3 now uses the fixed seed-0 four-board path. The displayed 2.00 → 1.00 → 0.00 bits and two launch trace are checked by `tests/test_lab_session.py`, `tools/smoke_lab.py` and [the browser walkthrough](four_world_walkthrough.md). This is a single demonstrator path, not an average result. Slide 6 retains the separate 150-case synthetic engine comparison. Slides 1 and 8 still require the lead's real team details and factual approval.
