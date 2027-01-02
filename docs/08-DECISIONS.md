# 08 — Decisions, risks and provenance

Record a decision with UTC date, caller, reason, affected files and whether a rung changes. The lead resolves category and product scope; a seat can document a question without silently changing the product.

| ID | Decision or open question | Owner | State |
| --- | --- | --- | --- |
| D-01 | Working product is BLACK BOX Lab, an adaptive investigation coach using the synthetic ball board first. | L | provisional; can change before source import |
| D-02 | Organizer registration confirms team Barmp in Open Challenge - Student Stream. Confirm every member's active-student status; mixed student/nonstudent teams need organizer clarification. | L | registration confirmed 31 Dec 2026; eligibility review open |
| D-03 | Imported 58 tracked files (`bbx/**`, `tests/**`, `LICENSE`, `pyproject.toml`, `uv.lock`) from `HACKATHON/MTTWorldModel` commit `b81eeaefd29c357015a33dfddcf145f897444ace`. Existing MIT licence retained. No `.git`, local logs, old README, or old submission documents copied. See `docs/11-BASELINE.md`. Do not claim this older work was created for this competition. | E | R-01 accepted 30 Dec 2026 |
| D-04 | Maintain one repo for the new entry, with one branch per rung and separate module ownership. | L | adopted for scaffold; branch rule superseded by D-11 (30 Dec 2026) |
| D-05 | No human learning-effect claim without a new user check. | All | adopted |
| D-06 | GitHub remote URL for this repository: `https://github.com/RioluMeltan/MTWorldModel`. Separate from prior `MTTWorldModel`. | L | supplied 30 Dec 2026 |
| D-07 | Video format/length beyond organizer's stated video requirement. | I | briefing deck accepts a video file or online link and states no time limit; internal target 2–3 min |
| D-08 | Register seat C (Forge, local OpenCode) for code problems; Rho keeps documentation, proposal, evidence and integration coordination. | L | adopted 30 Dec 2026 |
| D-09 | R-11 demo-video capture assigned to seat C (Forge) by the lead; the rung's owner stays P (Videx) and the storyboard in `docs/06-DEMO.md` stays the capture spec. | L/I | lead instruction 30 Dec 2026; prompt `prompts/05-forge-demo-video.md` |
| D-10 | Team name for the proposal: **Barmp**; affiliations and individual roles still to be confirmed by the lead. | L | given 30 Dec 2026; deck updated |
| D-11 | Commit and push directly to `main` for every change; no `r/<rung>-<slug>` branches and no pull requests. Old rung branches on the remote are history and were deleted. | L | adopted 30 Dec 2026; `AGENTS.md`, `docs/05-WORKFLOW.md`, `docs/09-WRAP.md`, `skills/rung/SKILL.md`, `prompts/*` updated |
| D-12 | New rung **R-21** (UI validation and improvement pass, Stage 2, owner I) added at the lead's request; scope exception: Rho may make presentation-only edits under `lab/ui/**` for it. R-13 now also waits on R-21. | L | added 30 Dec 2026; `docs/03-LADDER.md`, `docs/05-WORKFLOW.md` |
| D-13 | Use the locally recreated 140-second captioned MP4 for the competition submission. Forge's original video remains on its machine; no transfer is needed. | L | lead approved replacement in chat 31 Dec 2026; R-11 accepted |
| D-14 | Lead requested further work on product, slides and evaluation before shipping; add R-22 for a bounded four-board, two-launch lesson and refresh the proposal and demo to match. The earlier video approval applies only to the earlier file. | L/C | in progress 2 Jan 2027; no submission sign-off implied |

## Provenance ledger to complete at R-01 and R-10

| Component or claim | Origin and commit | Reused unchanged / modified / new | Evidence or licence |
| --- | --- | --- | --- |
| Hidden board simulator | `MTTWorldModel`, commit `b81eeae` | reused unchanged | MIT; engine tests in `docs/11-BASELINE.md` |
| Belief/selector/ambiguity engine | `MTTWorldModel`, commit `b81eeae` | reused unchanged | Existing engine results remain prior work; new Lab selector evaluation is in `reports/lab_evaluation.md` |
| Learner flow and feedback | this repository, R-05 through R-08 | new | `lab/session.py`, `lab/web.py`, `lab/ui/index.html`, `tests/test_lab_session.py`; nonbuilder walkthrough in `reports/nonbuilder_walkthrough.md` |
| Educational outcome claim | none yet | future | human data required |

## Change template

`<UTC> · <caller> · DECISION <ID>: <choice> · because <reason> · affects <files/rungs> · verification <check>`

2026-12-30 04:13 UTC · L · DECISION D-08: register seat C (Forge, local OpenCode) for code problems and keep Rho on generalist documentation/proposal/evidence/integration work · because the lead split the DeepSeek seat by problem type · affects `AGENTS.md`, `docs/05-WORKFLOW.md`, `docs/10-STACK.md`, `progress/forge.md` · verification docs-only; no rung status changed.
2026-12-30 04:24 UTC · L · DECISION D-11: every seat commits and pushes directly to `main`; no rung branches and no PRs · because the lead asked for one place to look and the remote held 18 stale `r/*` branches · affects `AGENTS.md`, `docs/05-WORKFLOW.md`, `docs/09-WRAP.md`, `skills/rung/SKILL.md`, `prompts/*` · verification docs-only; merged `r/*` branches deleted.
