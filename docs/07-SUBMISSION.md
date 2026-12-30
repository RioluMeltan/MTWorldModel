# 07 — Registration and submission runbook

## Official facts reviewed 30 Dec 2026 UTC

Source: [Cyberport’s AI Agents Challenge page](https://www.cyberport.hk/file/news/hong-kong-ai-agent-challenge-agents-in-actions/). The page is the source of truth if details change.

- Open Track has a Student Group and Commercial Group; Student Group applicants need supporting student documents. Teams may have up to five members, excluding advisers. The team must check whether every intended member fits its chosen category.
- Complete the official online registration form first. Cyberport says confirmation and an application ID arrive within **three working days**.
- After confirmation, email entry materials by **3 January 2027** to `aiagent_contest@cyberport.hk`. The page specifies the subject pattern `Application ID - AI Agent Challenge Proposal Submission` (Chinese equivalent shown on the page).
- Required entry materials described on the page: a project proposal in **PPT format**, in Chinese or English, and a **demo video**; an online video link is accepted. The proposal covers project/team, problem and users, agent technical architecture/workflow, and expected value. The page also encourages a working link, past experience, originality/resource disclosure and technical supporting material.
- Cyberport lists judging weights: technical innovation and safety **30%**, functionality and user experience **25%**, scenario fit **25%**, business/social impact **20%**.

The page reviewed did not expose a stable direct URL for the competition form in our source results. Use the registration control on the official page; **do not use the November participant-briefing form as the competition form**.

## Lead’s private checklist

1. Register now; select the intended team and category; save the application ID and confirmation privately. If any member is not a student, resolve eligibility before selecting Student Group. The public materials reviewed do not settle mixed-status team eligibility.
2. Confirm final team names, contributions and proof of student status where required. Do not place ID numbers or scans in this repo.
3. Review the PPT claim by claim against `docs/04-EVALUATION.md`; disclose pre-existing `MTTWorldModel` code/results and what was newly built for this entry.
4. Open every link in the package from a second browser/account. Check video audio, image legibility and PPT readability.
5. Email the organizer with the application ID in the subject and attach/link the materials. Check that the sent email contains everything and retain proof privately.

**Internal target:** freeze by **2 January**, deliver by **3 January**. This is a planning buffer because the application ID can take three working days. If the ID has not arrived, the lead should contact the organizer at the contest email and the PolyU notice contact; do not fabricate an ID or assume an unconfirmed email counts as entry.

## Submission inventory (no personal details)

| Item | Source of truth | State |
| --- | --- | --- |
| Registration and ID | lead’s private confirmation | pending |
| Team eligibility | lead’s private check | pending |
| PPT | `slides/BLACK-BOX-Lab-proposal.pptx` | draft built 30 Dec (R-10); team name Barmp added, individual details and lead claim review pending |
| Demo video/link | final lead-approved capture after R-11 | pending |
| Working repo link | `https://github.com/RioluMeltan/MTWorldModel` | app on `main`; unauthenticated `git ls-remote` read of `main` passed 30 Dec; browser access from a second account unverified |
| Existing/new work disclosure | PPT + `docs/08-DECISIONS.md` | draft slide 8 separates prior engine and new learner work; lead approval pending |
| Technical evidence | `reports/lab_evaluation.md` | generated; synthetic cases only |
| Email delivery | lead’s sent email | pending |
