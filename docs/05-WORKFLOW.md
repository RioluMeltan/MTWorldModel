# 05 — Three-machine workflow

## Start

The lead has supplied the GitHub repository `https://github.com/RioluMeltan/MTWorldModel` and gives all three seats appropriate access. Do not point the start prompts at the old `MTTWorldModel` remote. Send `prompts/01-videx-start.md` to the product Codex teammate, `prompts/02-khepra-start.md` to the engine Codex teammate, and `prompts/03-rho-start.md` to DeepSeek. The lead registers with Cyberport separately and keeps the application ID private.

The first checkout reads `AGENTS.md`, brief, contracts, ladder, evaluation and demo. Each seat confirms the repository baseline, writes `JOIN <UTC>` to its own progress file, and claims one rung. The old repository is read-only input for the import rung until the team chooses a snapshot. No teammate edits the old hackathon repository through this workflow.

## Ownership and concurrency

| Seat | Files normally owned | First parallel work |
| --- | --- | --- |
| E / Khepra | imported engine integration, `lab/agent/**`, `lab/api/**`, engine/agent tests, `reports/**`, `progress/khepra.md` | R-01 source baseline |
| P / Videx | `lab/ui/**`, browser tests, design assets, `progress/videx.md` | R-03 wireframe with fixture |
| I / Rho | `docs/**` except rung status cells, `slides/**`, `prompts/**`, `progress/rho.md` | R-04 proposal outline |
| C / Forge | code fixes under `lab/**`, `bbx/**`, `tests/**`, `tools/**` for lead-assigned code problems, `progress/forge.md` | break-fix on open code issues |
| L / lead | `progress/lead.md`, private registration/submission | R-00 registration |

R-02 establishes the new lesson interface. P can build against a fixture before that lands, then integrates after it merges. E never edits P's UI; P never implements hidden-world inference. I owns the wording and proposal, but cannot mark an untested product claim as passing. The lead makes final category, scope and submission decisions. Rho remains the generalist seat for documentation, proposal, evidence reconciliation and integration coordination; Forge handles code problems. Existing P/E module ownership applies while their rungs are open, and claiming another seat's rung still requires a lead reassignment.

## One rung at a time

1. `git fetch origin`; inspect `origin/main`, working tree and the `STATE` line. Sync before claiming.
2. Choose an open `[ ]` rung assigned to your seat with satisfied dependencies. Append `CLAIM <ID> <UTC>` to your progress log and change only that rung to `[~]` on your branch.
3. Implement the smallest end-to-end slice that can pass its acceptance. Run the exact check and record output. Record failures as failures.
4. Push `r/<ID>-<slug>` and open a PR describing change, acceptance command/output, limitations, and any contract impact. Review with the affected seat for a seam change.
5. Merge after checks pass and the branch is current. Change your row to `[x]` and append `DONE <ID> <merge SHA> <evidence>` to your own log. If no GitHub remote exists yet, create a local commit and report `REMOTE BLOCKED`; do not claim remote merge.
6. Re-read the open stage. If you landed its final required rung, run its gate evidence and update `STATE` to the next stage. A failed gate stays open.

## Integration and conflicts

- Shared files are the common source of conflicts; keep work inside owned paths. A new interface needs an agreed contract update before dependent implementation.
- Never cherry-pick an unfinished teammate branch to satisfy a dependency. Read it for context, but accept only merged `main` evidence.
- When a seat is offline, the lead may `REASSIGN` a rung. Record old/new owner and affected files in `docs/08-DECISIONS.md`; a half-built branch gets a handoff note in its progress file.
- If the proposal or demo contradicts the running app, the app and test evidence win. Edit the proposal/video script.
- Stage 2 prioritizes deliverability. If a new feature threatens the freeze, cut it and document the missing capability. Never fake the click path.

## Status report after a rung

Use five lines, labelled with the assigned name:

`<Name> · rung <ID> · <state>`  
`Passed: <specific command or human check>`  
`Unverified: <specific gap>`  
`Next: <ID or wrap>`  
`Blocked: <dependency or none>`

No model-provider benchmark assumptions are built into the ownership. Assign tasks by module and expertise; use the cheaper model for repetitive documentation only when it can verify sources and leave the implementation evidence intact. If a model is unavailable, the seat is a role that another teammate can cover after the lead records a reassignment.
