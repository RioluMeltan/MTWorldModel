# Start here — handoff to a teammate and their Hermes or Codex

This package contains two separate things:

1. **`project/`** — the current BLACK BOX Lab repository: working learner app, imported engine, tests, generated evaluation, brief, agent workflow, rung ladder, prompts, submission runbook and an editable proposal draft. It has no application ID or demo video yet.
2. **`reference/MTTWorldModel/`** — a read-only snapshot of the team's existing BLACK BOX codebase, included for provenance. Its MIT licence is included. It is **prior work**. The source commit is `b81eeaefd29c357015a33dfddcf145f897444ace`. The selected engine files have already been imported into `project/` and documented in `project/docs/11-BASELINE.md`; do not import them again.

The original user prompt is in `project/inputs/ORIGINAL-PROMPT.txt`. It mentions a PDF and exported chat, but neither was supplied with this handoff. The project files contain the current interpretation and the official contest facts reviewed on 30 December 2026 UTC.

## Give this prompt to your Hermes or Codex

> Your assigned name for this handoff is **Rho**. You are receiving a ZIP containing `project/` and a read-only `reference/MTTWorldModel/` snapshot. Read `project/AGENTS.md`, `project/README.md`, `project/docs/03-LADDER.md`, `project/docs/05-WORKFLOW.md`, `project/docs/07-SUBMISSION.md`, `project/slides/README.md`, `project/reports/lab_evaluation.md`, and `project/reports/nonbuilder_walkthrough.md` first. Then run `python project/tools/ladder_status.py`. The remote is https://github.com/RioluMeltan/MTWorldModel; pull the current `main` before editing. R-01 through R-09 and R-12 have code and evaluation evidence; the Stage 1 lesson gate has a nonbuilder browser walkthrough. R-10 has a proposal draft with team name Barmp, awaiting lead review and confirmed affiliations and individual roles; registration, video and delivery are pending. Help the human lead complete registration; never invent an application ID. The `reference/` code is prior work and was already imported in a documented rung. Keep reused material disclosed. Your coordination role is Rho. If the human lead assigns you a coding seat, use the assigned name **Videx** (UI) or **Khepra** (engine), record the reassignment, and follow that seat’s prompt. Report what exists, what is missing, and the next ready rung. Do not claim the competition entry is submitted.

## What the human teammate needs to do

- Use the new GitHub repository https://github.com/RioluMeltan/MTWorldModel for `project/`. An unauthenticated Git read of `main` passed on 30 December 2026. The ZIP contains files, not Git history; clone the remote for collaboration and treat this package as a readable snapshot.
- The seat prompts already point to the new repository; send them to the assigned teammates.
- Register through the [official Cyberport page](https://www.cyberport.hk/file/news/hong-kong-ai-agent-challenge-agents-in-actions/) immediately. Confirmation and an application ID can take three working days; the listed entry deadline is **3 January 2027**. Keep personal and application details out of Git.
- Decide which human/model operates which seat. The package's default allocation is Rho (coordination/proposal), Videx (learner UI), Khepra (engine and evaluation), and the user as lead.

Run the app from the repository root with `uv run uvicorn lab.web:app --host 127.0.0.1 --port 8765` and open `http://127.0.0.1:8765/`. The draft is `project/slides/BLACK-BOX-Lab-proposal.pptx`; check `project/reports/proposal_claim_audit.md` and add confirmed team details before submission. The submission PPT and video must show this **new learner flow** and disclose reuse of the earlier BLACK BOX engine.
