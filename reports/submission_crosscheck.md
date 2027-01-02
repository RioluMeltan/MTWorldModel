# Submission crosscheck — updated 2 January 2027

This is the technical part of R-13. It compares the current proposal, demo and
repository evidence. It does **not** replace the lead's review, human roster,
Student Stream eligibility check or submission email.

| Item | Current evidence | Result |
| --- | --- | --- |
| Proposal format | `slides/BLACK-BOX-Lab-proposal.pptx` opens in PowerPoint; 8 slides, 810,876 bytes | Within briefing limit of 10 pages / 10 MB; slides 2, 3 and 6 rendered and inspected 2 January |
| Human team | Slide 1 and slide 8 explicitly request confirmed names, affiliations and contributions; slide 8 labels AI tools separately from entrants | Lead must fill and approve |
| Prior/new work | Slide 8 discloses imported MIT engine and new learner layer | Matches `docs/11-BASELINE.md` |
| Learner path | Slide 3 and video show the fixed seed-0 four-board lesson, two advised launches and 2.00 → 1.00 → 0.00 bits | Matches `reports/four_world_walkthrough.md`; single synthetic fixture, no learning-effect claim |
| Evaluation | Slide 6 and video closing card say 150 synthetic 4/8/16-world engine cases, 2.504 vs 1.801 vs 1.521 realized bits | Matches `reports/stress_evaluation.md`; 8/16-world sets are engine-only; no human-learning claim |
| Ambiguity | Slide 5 and video show 27 standard launches unable to split the known pair and an extra −45° suggestion outside legal learner actions | Matches independent simulator check in `reports/lab_evaluation.md` |
| Demo | `demo-out/blackbox-lab-demo.mp4`, H.264, 1920x1080, 180.20 seconds, captioned, no audio track | Full decode and sampled frames passed; latest revision needs lead playback approval |
| Repo | `https://github.com/RioluMeltan/MTWorldModel` on `main` | Working app and reproducibility notes available; second-account link check pending |
| Organizer delivery | `docs/07-SUBMISSION.md` gives address, subject pattern, deadline and private-ID handling from the supplied briefing and confirmation | Lead has not sent the entry |

The proposal is still a **draft**. The final human roster and the organizer email
are private lead actions. R-13 remains open until the lead signs off the factual
claims and checks the actual attached files or link from a second account.

`python tools/submission_preflight.py --ffprobe <local ffprobe> --require-handoff`
must be rerun after the latest ZIP rebuild. The human placeholders on slides 1
and 8, roster and factual sign-off remain open; R-13 cannot be accepted from
this technical check alone.
