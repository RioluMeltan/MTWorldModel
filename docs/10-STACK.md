# 10 — Agent and machine allocation

The team has three human-operated machines and four AI-assisted seats: one DeepSeek generalist seat (Rho), one local OpenCode code seat (Forge), and two Codex seats (Videx and Khepra). There is one new GitHub repository. No assumption that a named model is intrinsically better or cheaper is used as an acceptance criterion; model versions, access, limits and prices can change. The schedule is too short for a model bake-off before starting the product.

| Work | Primary seat | Why the split helps | Verification |
| --- | --- | --- | --- |
| Proposal, source ledger, integration coordination | Rho / DeepSeek | Repetitive text and evidence reconciliation can be done independently of UI/engine edits. | Lead checks factual claims against source and build. |
| Code problems, implementation fixes, debugging, tests and tooling | Forge / local OpenCode | Keeps code fixes with one owner while Rho handles documentation, proposal and evidence work. | Command output recorded in `progress/forge.md` or the PR. |
| Learner flow and visual demo | Videx / Codex | One owner keeps interface states consistent and can work against a fixture. | Nonbuilder walkthrough at phone and desktop widths. |
| Engine import, agent decision loop and evaluation | Khepra / Codex | One owner holds the truth boundary and the new API contract. | Automated boundary and agent-behaviour checks. |

Optimize **accepted work per hour and per cost**, not tokens alone. Each seat logs effort and blockers in its own progress file. If one seat repeatedly fails its acceptance check or cannot reach its machine, the lead reassigns that rung and records the reason. Do not silently switch a half-built rung to another person; hand over the WIP commit, failing check and remaining files first.

The existing `MTTWorldModel` source is the starting point, so the most valuable time saving is a controlled import and thin educational layer. Preserve the original project rather than running simultaneous edits in two repos. Do not require a GPU or a hosted model for the initial lesson: the current inference stack uses a small finite candidate family. Any optional LLM explanation is downstream of computed decisions and must be removable without breaking the lesson.
