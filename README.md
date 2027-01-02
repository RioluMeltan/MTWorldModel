# BLACK BOX Lab — AI Agents Challenge workspace

If you received the ZIP from a teammate, begin with `START-HERE-FOR-FRIEND.md` at the archive root.

This repository plans an **adaptive investigation coach** for the Hong Kong AI Agents Challenge. A learner explores a hidden simulated system. The agent recommends an informative next experiment, explains the remaining possibilities, predicts an untried experiment, and says when the available measurements cannot settle the answer. The initial lesson uses the existing BLACK BOX ball-board simulator. It is an educational prototype, not a validated diagnostic tool.

**Current state:** the prior BLACK BOX engine is imported, and the live learner loop supports recommendations, forecasts, ambiguity guidance, experiments and a lesson review. The default fixed four-board lesson takes two advised launches. A bounded synthetic evaluation, a nonbuilder walkthrough of the original two-board modes and an editable proposal draft are available. Barmp's Open Challenge Student Stream registration is confirmed. The latest captioned demo needs lead playback approval. Proposal review, human team details, eligibility check and submission remain open. See [baseline provenance](docs/11-BASELINE.md) before treating old engine results as evidence for this entry.

## Start here

1. Barmp's registration is confirmed in the Open Challenge Student Stream. The lead keeps the private reference number and student documents outside Git and verifies every member's eligibility.
2. Read [AGENTS.md](AGENTS.md), [the brief](docs/00-BRIEF.md), [the ladder](docs/03-LADDER.md), and [the workflow](docs/05-WORKFLOW.md).
3. The two Codex teammates receive the prompts in `prompts/01-videx-start.md` and `prompts/02-khepra-start.md`. The lead gives the DeepSeek seat `prompts/03-rho-start.md`.
4. Clone or pull the new repository at [RioluMeltan/MTWorldModel](https://github.com/RioluMeltan/MTWorldModel). This is separate from the old `MTTWorldModel` repository.

Run `python tools/ladder_status.py` to see ready and blocked rungs in the open stage. The script reads the ladder; it never claims work or edits statuses.

The [learner wireframe](lab/ui/wireframe.html) is a fixture-backed six-step preview. It clearly labels its data as sample content. The [live page](lab/ui/index.html) implements the integrated lesson through R-08.

To try the **live** lesson, follow the [clean-clone setup](docs/12-REPRODUCE.md). The default four-board mode takes two useful launches; the original two-board separable and ambiguity modes remain available. The smoke check covers the HTTP flow and hidden-state boundary; `python -m tools.evaluate_lab` and `python -m tools.evaluate_stress` regenerate distinct bounded synthetic evaluations.

## Submission clock

The organizer's confirmation sets **3 January 2027 at 11:59 PM HKT** as the registration and proposal deadline. The briefing accepts a PPT/PDF proposal of at most 10 pages and 10 MB plus a demo video or online link, sent by email with the private reference in the subject. See [submission runbook](docs/07-SUBMISSION.md). The local target to freeze the package is **2 January**, leaving 3 January for delivery and receipt checks. This is a team target, not an organizer rule.

## Project map

| File | Purpose |
| --- | --- |
| `docs/00-BRIEF.md` | Product, user, claims, scope and limits |
| `docs/01-PRINCIPLES.md` | Quality and evidence rules |
| `docs/02-CONTRACTS.md` | Module and data seams before coding |
| `docs/03-LADDER.md` | Claimable work and acceptance checks |
| `docs/04-EVALUATION.md` | Experiments and decision metrics |
| `docs/05-WORKFLOW.md` | Main-branch workflow, ownership, handoffs and gates |
| `docs/06-DEMO.md` | Submission video storyboard |
| `docs/07-SUBMISSION.md` | Registration and delivery runbook |
| `docs/08-DECISIONS.md` | Open decisions and change log |
| `docs/09-WRAP.md` | Freeze and integration procedure |
| `docs/10-STACK.md` | Three-machine allocation and cost/quality rule |
| `docs/11-BASELINE.md` | Imported engine provenance and test limits |
| `docs/12-REPRODUCE.md` | Verified clean-clone setup and checks |
| `docs/14-OPEN-ITEMS.md` | Remaining human team details and delivery actions |
| `reports/nonbuilder_walkthrough.md` | Independent end-to-end lesson check and screenshots |
| `reports/ui_validation.md` | Mobile/desktop UI pass and before/after screenshots |
| `slides/BLACK-BOX-Lab-proposal.pptx` | Editable proposal draft; needs team details and lead review |
| `progress/` | One log per seat |
| `prompts/` | Ready-to-send start and wrap prompts |

The source repository and this submission are separate projects. Reused code, results and media must be identified in the proposal; new results for the learner workflow need their own evaluation.
