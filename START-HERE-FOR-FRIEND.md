# Start here — handoff to a teammate and their Hermes or Codex

This package contains two separate things:

1. **`project/`** — the new BLACK BOX Lab planning repository: brief, agent workflow, rung ladder, acceptance checks, start prompts, and submission runbook. It does **not** yet contain a working Lab application, an application ID, a proposal PPT, or a video.
2. **`reference/MTTWorldModel/`** — a read-only snapshot of the team's existing BLACK BOX codebase, used as technical starting material. Its MIT licence is included. It is **prior work**, not work completed for the AI Agents Challenge. The source commit is `b81eeaefd29c357015a33dfddcf145f897444ace`.

The original user prompt is in `project/inputs/ORIGINAL-PROMPT.txt`. It mentions a PDF and exported chat, but neither was supplied with this handoff. The project files contain the current interpretation and the official contest facts reviewed on 30 December 2026 UTC.

## Give this prompt to your Hermes or Codex

> Your assigned name for this handoff is **Rho**. You are receiving a ZIP containing `project/` and a read-only `reference/MTTWorldModel/` snapshot. Read `project/AGENTS.md`, `project/README.md`, `project/docs/00-BRIEF.md`, `project/docs/03-LADDER.md`, `project/docs/05-WORKFLOW.md`, and `project/docs/07-SUBMISSION.md` first. Then run `python project/tools/ladder_status.py`. Check the current repo status rather than assuming any rung is done. The `reference/` code is prior work; preserve its MIT licence and document exactly what you reuse. The remote for `project/` is https://github.com/RioluMeltan/MTWorldModel; help the human lead urgently complete registration; never invent an application ID. Your coordination role is Rho. If the human lead assigns you a coding seat, use the exact assigned name **Videx** (UI) or **Khepra** (engine), update the ladder decision log, and follow that seat’s prompt. Report what exists, what is missing, and the next ready rung. Do not present the scaffold as a finished competition entry.

## What the human teammate needs to do

- Use the new GitHub repository https://github.com/RioluMeltan/MTWorldModel for `project/`. Do not push `reference/MTTWorldModel/` as if it were new work; the engine import rung chooses the files and records provenance.
- The seat prompts already point to the new repository; send them to the assigned teammates.
- Register through the [official Cyberport page](https://www.cyberport.hk/file/news/hong-kong-ai-agent-challenge-agents-in-actions/) immediately. Confirmation and an application ID can take three working days; the listed entry deadline is **3 January 2027**. Keep personal and application details out of Git.
- Decide which human/model operates which seat. The package's default allocation is Rho (coordination/proposal), Videx (learner UI), Khepra (engine and evaluation), and the user as lead.

The package is a starting workspace. The submission PPT and video must show the **new learner flow** actually running and disclose reuse of the earlier BLACK BOX engine.
