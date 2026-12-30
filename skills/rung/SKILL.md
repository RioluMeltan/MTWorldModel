---
name: rung
description: Claim, implement and close one BLACK BOX Lab ladder rung.
---

Read `docs/03-LADDER.md` and `docs/05-WORKFLOW.md`. Fetch the remote (`git fetch origin`) before claiming. Confirm stage, owner, dependencies and status. Append a timestamped claim to your own progress file, change only your row to `[~]`, and commit that claim directly to `main` — there are no per-rung branches or pull requests (lead rule D-11). Run the stated acceptance. Commit to `main` with the rung ID in the subject plus the acceptance command, output and limitations, then push (`git pull --rebase` first if `main` moved). Mark `[x]` only after the commit is on `origin/main`. For blocked work, record the dependency and take a different open rung. Never claim another seat's rung without a lead reassignment.
