# 06 — Live demo and video capture guide

The competition asks for a demo video and accepts an online link. The source reviewed states no duration limit; **two to three minutes** is our production target. Capture the real local app in `lab/ui/index.html`, not the older fixture wireframe or prior BLACK BOX video. The UI displays simulated sensor readings; it has no ball animation. Label it a bounded synthetic lesson.

## Prepare

1. From the repository root, install dependencies from `uv.lock` and run `uv run uvicorn lab.web:app --host 127.0.0.1 --port 8765`. Open `http://127.0.0.1:8765/` at desktop width. If `uv` is unavailable, use a Python 3.11+ environment with `numpy`, `fastapi` and `uvicorn`, then run `python -m uvicorn lab.web:app --host 127.0.0.1 --port 8765`.
2. Run `python tools/smoke_lab.py` in a second terminal. Start the screen capture only after it passes. The app uses `seed=0` in the browser, so starting a new lesson reproduces its simulated readings.
3. Use a fresh browser tab with readable zoom. Keep the candidate bars, recommendation, forecast and lesson review on screen. Do not show private student documents, application ID or browser notifications.

## Capture sequence

| Time target | On-screen action | Narration or caption | Evidence to show |
| --- | --- | --- | --- |
| 0:00–0:15 | Start the default **Four boards** lesson. | “Four candidate boards start equally likely.” | Four candidates begin at 25% each and 2.00 bits of uncertainty. |
| 0:15–0:55 | Ask the agent, save a forecast and run the first selected launch. | “The agent scores legal launches by expected reduction in uncertainty. The forecast is saved before the reading.” | 1.50 expected bits; the actual noisy reading leaves two candidates and 1.00 bit. |
| 0:55–1:18 | Ask again, save a second forecast and run the next launch. | “The agent scores the remaining options again.” | 1.00 expected bit; the observed path reaches 0.00 bits. |
| 1:18–1:45 | Reveal and show the two-step review. | “Reveal shows both choices and readings.” | Hidden layout appears only after reveal; review has both trace steps. |
| 1:45–2:30 | Select the ambiguity lesson; ask, forecast, run and reveal. | “Standard launches cannot separate these two boards. The added angle is a suggestion outside the current legal actions.” | Zero expected gain, unresolved message and independently checked added angle. |
| 2:30–2:55 | Show the result card. | “Across 150 synthetic engine cases, the agent averaged 2.504 realized bits, versus 1.801 fixed-first and 1.521 seeded random.” | Exact sample, seed and limits from `reports/stress_evaluation.md`; no human learning claim. |

## What the recording must communicate

- The learner can choose their own launch. The agent suggests one and explains its computed information value.
- The forecast is visible **before** the observation. The synthetic observation updates the belief.
- An unresolved state is an honest result: the pair is equivalent under standard probes in the noiseless model. The suggested `entry=1, angle=-45, speed=2` launch is outside the current legal 27 and was independently checked to separate the pair.
- The hidden layout is not in ordinary learner responses. Reveal is an explicit end action.
- The prototype has no measured learning gain, teacher pilot or deployed classroom use.

## Review before delivery

The current local capture is produced by `demo/record_demo.py` and is documented in `demo/README.md`. It has no audio track. Watch the exported video with captions and muted, confirm all text is readable, the two lesson modes are distinguishable, and the final review remains on screen long enough to read. Verify the video file or share link from another account/device. The lead supplies the final file or link to the organizer; recording is not submission.
