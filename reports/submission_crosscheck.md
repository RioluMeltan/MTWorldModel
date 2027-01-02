# Submission crosscheck — 31 December 2026

This is the technical part of R-13. It compares the current proposal, demo and
repository evidence. It does **not** replace the lead's review, human roster,
Student Stream eligibility check or submission email.

| Item | Current evidence | Result |
| --- | --- | --- |
| Proposal format | `slides/BLACK-BOX-Lab-proposal.pptx` opens in PowerPoint; 8 slides, 210,250 bytes | Within briefing limit of 10 pages / 10 MB; redesigned pages rendered and inspected 31 December |
| Human team | Slide 1 and slide 8 explicitly request confirmed names, affiliations and contributions; slide 8 labels AI tools separately from entrants | Lead must fill and approve |
| Prior/new work | Slide 8 discloses imported MIT engine and new learner layer | Matches `docs/11-BASELINE.md` |
| Evaluation | Slide 6 and video closing card say 12 synthetic two-world cases, 1.000 vs 0.667 vs 0.667 expected bits | Matches `reports/lab_evaluation.md`; no human-learning claim |
| Ambiguity | Slide 5 and video show 27 standard launches unable to split the known pair and an extra −45° suggestion outside legal learner actions | Matches independent simulator check in `reports/lab_evaluation.md` |
| Demo | `demo-out/blackbox-lab-demo.mp4`, H.264, 1920x1080, 140 seconds, captioned, no audio track | Full decode and sampled frames passed; lead approved replacement in chat on 31 December; R-11 accepted |
| Repo | `https://github.com/RioluMeltan/MTWorldModel` on `main` | Working app and reproducibility notes available; second-account link check pending |
| Organizer delivery | `docs/07-SUBMISSION.md` gives address, subject pattern, deadline and private-ID handling from the supplied briefing and confirmation | Lead has not sent the entry |

The proposal is still a **draft**. The final human roster and the organizer email
are private lead actions. R-13 remains open until the lead signs off the factual
claims and checks the actual attached files or link from a second account.

`python tools/submission_preflight.py --ffprobe <local ffprobe> --require-handoff`
confirmed the 8-slide proposal, 140-second MP4 and current friend ZIP. It correctly
flagged the slide 1 “to be confirmed” and “proposal draft” text and the slide 8
“Lead to insert” human-roster placeholder. The same check from an extracted
handoff `project/` directory located the sibling `demo/` video and reported those
same outstanding placeholders.
