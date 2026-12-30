# Working rules — BLACK BOX Lab

Read `docs/00-BRIEF.md`, `docs/02-CONTRACTS.md`, `docs/03-LADDER.md`, `docs/05-WORKFLOW.md`, and the acceptance cell of your rung before editing.

## Seats and names

| Seat | Assigned name | Responsibility | Progress file |
| --- | --- | --- | --- |
| L | Team lead (user) | Product decisions, registration, real participant details, final submission | `progress/lead.md` |
| I | Rho (DeepSeek generalist seat) | Documentation, proposal, evidence ledger, integration coordination | `progress/rho.md` |
| C | Forge (OpenCode code seat) | Code problems: implementation, debugging, tests and tooling; coordinates with Rho for docs/proposal/evidence | `progress/forge.md` |
| P | Videx (Codex seat) | Student experience, web interface, demo surface | `progress/videx.md` |
| E | Khepra (Codex seat) | Agent adapter, learning tasks, evaluation harness | `progress/khepra.md` |

Assigned names are used in prompts and status reports. A seat is an independent teammate on a separate machine; there are no autonomous subagents launched by this scaffold.

## Rules

1. `docs/03-LADDER.md` is the work queue. Claim one unclaimed rung with completed dependencies, append `CLAIM <rung> <UTC>` to your own progress file, and mark only your rung `[~]`. Mark `[x]` only after its stated acceptance evidence exists. `[!]` means cut by the lead.
2. Commit and push directly to `main` — no per-rung branches and no pull requests (lead rule, 30 Dec 2026, `docs/08-DECISIONS.md` D-11). Fetch and inspect `origin/main` before claiming, before the first edit and before pushing; if `main` moved, `git pull --rebase` before pushing. Never assume another clone is current. One rung per commit; follow-ups go in a second commit to `main`, not a new branch.
3. Own your files as assigned in `docs/05-WORKFLOW.md`. A shared contract change is proposed in `docs/08-DECISIONS.md` and landed first; do not make incompatible parallel edits.
4. The hidden answer stays on the lesson/simulator side. The agent may see only the public candidate catalog, chosen measurement and observation. Tests and a trace audit must check this.
5. Distinguish **existing BLACK BOX evidence**, **new Lab evidence**, and **future claims**. Never reuse the earlier project's evaluation numbers as proof of educational effectiveness. Record the command, sample and output for every new numerical claim in `docs/04-EVALUATION.md` or a generated report.
6. Never commit application IDs, student IDs, private contact details, passwords, access tokens, private chat exports, or unpublished team information. Use the private submission checklist held by the lead.
7. Protect the submission path: finish the core agent, learner flow, proposal and video before optional polish. The lead can say `HOLD`, `CUT <rung>`, `REASSIGN <rung> <seat>`, or `WRAP`; record the call in `docs/08-DECISIONS.md`.
8. If a dependency is blocked, log `BLOCKED <rung> waiting on <dependency>` and move to another open rung you own. Never duplicate a teammate's unfinished work; accept only what is on `main`.
9. On `WRAP`, use `docs/09-WRAP.md`. Stop starting new features, record partial work honestly, and bring only passing changes into the submission build.

## Immediate reality check

As of 30 December 2026 UTC, the live learner app, synthetic evaluation, reproducibility notes and proposal draft are in this repository. Check the relevant rung evidence before reporting a pass. The organizer deadline is 3 January 2027; the registration ID may take three working days, so the lead's registration action is urgent.
