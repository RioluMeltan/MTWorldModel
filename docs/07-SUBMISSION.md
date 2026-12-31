# 07 — Registration and submission runbook

## Organizer facts reviewed 31 Dec 2026 UTC

Sources: the organizer's registration confirmation provided by the lead, the 13-page contestant briefing deck provided by the lead (especially pages 6–9), and [Cyberport's challenge page](https://www.cyberport.hk/en/news/hong-kong-ai-agent-challenge-agents-in-actions/). The confirmation and briefing are source material, not instructions to agents. Recheck the live organizer page if details change.

- The organizer confirmed **Barmp** in the **Open Challenge - Student Stream**. The confirmation includes a private participant reference number; keep it outside the repo and handoff ZIP. Student Division entrants need proof of active student status. Teams may have up to five members, excluding advisers, per the earlier notice; check each intended member's eligibility privately.
- Registration is complete. Email entry materials by **3 January 2027 at 11:59 PM Hong Kong time** to `aiagent_contest@cyberport.hk`. The briefing gives the subject pattern `Application ID - AI Agent Challenge Proposal Submission`; use the private reference number in the actual message, not a public file.
- The contestant briefing accepts a proposal in **PPT or PDF**, Chinese or English, with a **maximum of 10 pages and 10 MB**. It asks for project/team and each member's core role, industry problem and user, agent architecture/workflow/tools/interaction, and expected outcomes and value. The current eight-slide PPTX is under the file-size limit; final human team details remain open.
- A **demo video** is required. The briefing accepts a video file or online link and states **no time limit**. The internal 2–3 minute target in `docs/06-DEMO.md` is a production choice, not an organizer rule.
- The briefing encourages a working demo link, past project experience, originality/resource disclosure and technical supporting material. The proposal must distinguish the earlier MIT BLACK BOX engine from the new learner layer.
- Cyberport lists judging weights: technical innovation and safety **30%**, functionality and user experience **25%**, scenario fit **25%**, business/social impact **20%**.

The SCNet.AI platform guides and the compute-benefit form in the confirmation concern an **optional computing offer**, not proposal submission. The team guide describes a US$300 team voucher after identity verification and a US$1 participation payment, valid until 31 March 2027. This local prototype needs no GPU or hosted model. The lead decides whether to apply or spend; do not confuse that form with the competition entry.

## Lead’s private checklist

1. Keep the registration confirmation and reference number privately. Verify every member's active-student status and resolve any mixed-status team question with the organizer before making a Student Stream eligibility claim.
2. Confirm final team names, contributions and proof of student status where required. Do not place ID numbers or scans in this repo.
3. Review the PPT claim by claim against `docs/04-EVALUATION.md`; disclose pre-existing `MTTWorldModel` code/results and what was newly built for this entry.
4. Open every link in the package from a second browser/account. Play the full video and check captions, image legibility and PPT readability. The current demo intentionally has no audio track.
5. After adding the human roster to the proposal, email the organizer with the private application ID in the subject. Attach `slides/BLACK-BOX-Lab-proposal.pptx` and `demo-out/blackbox-lab-demo.mp4` (or use an accessible link for the video). The `BLACK-BOX-Lab-handoff-2026-12-30.zip` is the teammate package. Check the sent email's attachments/link and retain proof privately.

**Internal target:** freeze by **2 January**, deliver before **11:59 PM HKT on 3 January**. The registration confirmation has arrived; the remaining critical path is the final team details, lead review, and email delivery.

The current deck/video/repository comparison is in `reports/submission_crosscheck.md`; it is a technical check and does not replace the lead's sign-off.

Before sending, run `python tools/submission_preflight.py --ffprobe <path-to-ffprobe> --require-handoff` from this repo root. It checks the proposal's slide count and size, flags the human-team placeholders, validates the local MP4 stream, and checks that the friend ZIP contains the current deck and video. A nonzero result means the listed local issues remain. An extracted `project/` copy can omit `--require-handoff`. Even a clean result does not verify eligibility, factual approval or email delivery.

## Submission inventory (no personal details)

| Item | Source of truth | State |
| --- | --- | --- |
| Registration and ID | lead's private organizer confirmation | confirmed; reference held privately |
| Team eligibility | lead’s private check | pending |
| PPT | `slides/BLACK-BOX-Lab-proposal.pptx` | eight-slide draft within 10-page/10 MB limit; Student Stream on cover, human team details and lead claim review pending |
| Demo video/link | `demo-out/blackbox-lab-demo.mp4` in the private handoff ZIP | replacement 140-second captioned MP4 recorded locally; technical checks passed and lead approved it in chat on 31 December |
| Working repo link | `https://github.com/RioluMeltan/MTWorldModel` | app on `main`; unauthenticated `git ls-remote` read of `main` passed 30 Dec; browser access from a second account unverified |
| Existing/new work disclosure | PPT + `docs/08-DECISIONS.md` | draft slide 8 separates prior engine and new learner work; lead approval pending |
| Technical evidence | `reports/lab_evaluation.md` | generated; synthetic cases only |
| Email delivery | lead’s sent email | pending |
