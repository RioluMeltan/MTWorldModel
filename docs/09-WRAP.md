# 09 — Wrap and integration

The lead triggers `WRAP` at the internal freeze or earlier if schedule requires. At that moment, every seat stops claiming new rungs. Use `prompts/04-wrap.md` for the exact handoff message.

## Each seat

1. Fetch main. For the current rung, run its acceptance check. If green, commit/push and open a PR. If incomplete, commit to its branch as work in progress and report exactly what runs and what fails; do not mark `[x]`.
2. Append a `FINAL` block to your own progress file: UTC, branch/commit, done rungs with evidence, partial work, unverified claims, and one next action.
3. Stop touching shared files after handoff. Provide the lead and Rho a link to PR/branch and the exact run command.

## Integration (Rho with lead)

1. Merge passing PRs in dependency order. Do not merge a visually impressive feature with a broken truth boundary or non-running lesson.
2. Run the full demo from a clean checkout following the README. Rerun the relevant checks on the integrated commit. Update the proposal to match actual behaviour and the generated results.
3. Choose the best available ship line. If S1 failed, disclose a limited technical demo; remove any unsupported statement about a completed educational flow. Record cuts in the ladder.
4. Rehearse video capture and freeze the PPT/video/repo links. Verify external access and no secrets.
5. The lead completes private registration/submission steps in `docs/07-SUBMISSION.md`. Rho records only the public state (`submitted`/time) in `progress/lead.md` with the lead's confirmation; no application ID.

## After submission

Tag the exact submitted commit after the lead confirms delivery. Preserve the video and PPT that were sent. New improvements move to Stage 3 on fresh branches and must not rewrite the historical submitted package. If shortlisted, reopen the ladder through a lead decision and give each new claim a fresh evaluation.
