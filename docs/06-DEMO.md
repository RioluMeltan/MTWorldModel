# 06 — Live demo and video capture guide

The competition asks for a demo video and accepts an online link. The source reviewed states no duration limit; **two to three minutes** is our production target. Capture the real local app in `lab/ui/index.html`, not the older fixture wireframe or prior BLACK BOX video. The UI displays simulated sensor readings; it has no ball animation. Label it a bounded synthetic lesson.

## Prepare

1. From the repository root, install dependencies from `uv.lock` and run `uv run uvicorn lab.web:app --host 127.0.0.1 --port 8765`. Open `http://127.0.0.1:8765/` at desktop width. If `uv` is unavailable, use a Python 3.11+ environment with `numpy`, `fastapi` and `uvicorn`, then run `python -m uvicorn lab.web:app --host 127.0.0.1 --port 8765`.
2. Run `python tools/smoke_lab.py` in a second terminal. Start the screen capture only after it passes. The app uses `seed=0` in the browser, so starting a new lesson reproduces its simulated readings.
3. Use a fresh browser tab with readable zoom. Keep the candidate bars, recommendation, forecast and lesson review on screen. Do not show private student documents, application ID or browser notifications.

## Capture sequence

| Time target | On-screen action | Narration or caption | Evidence to show |
| --- | --- | --- | --- |
| 0:00–0:15 | Show the sealed board and the two candidate bars in **Two separable boards**. Click **Start lesson**. | “The learner is investigating a hidden simulated board.” | Two candidates begin at 50% each and 1.00 bit of uncertainty. |
| 0:15–0:35 | Click **Ask the agent**. Pause on its selected launch and explanation. | “The agent chooses a legal probe for expected uncertainty reduction.” | The computed expected-bit score and reason, including comparison or tie wording. |
| 0:35–0:55 | Click **Forecast selected probe**. Pause before running it, then click **Run selected probe**. | “The forecast is saved before the noisy sensor reading arrives.” | 90% forecast interval appears first; then observation, candidate bars and entropy update. No animation is implied. |
| 0:55–1:10 | Click **Reveal board** and show **Lesson review**. | “The review links the learner’s choice, agent advice and remaining model uncertainty.” | Actual layout and one-step trace appear only after reveal. |
| 1:10–1:35 | Select **Two boards standard launches cannot separate**, click **Start lesson**, then **Ask the agent**. | “Some candidate boards cannot be separated by any of the 27 standard launches.” | The unresolved message, zero expected gain, and proposed added angle. |
| 1:35–1:55 | Click **Forecast selected probe**, **Run selected probe**, then **Reveal board**. | “The added angle is a verified suggestion, not currently a legal learner action.” | Candidate bars remain near 50/50; review states the structural limit. |
| 1:55–2:20 | End on a simple title card or the app with the report caption. | “In 150 synthetic engine cases, the chosen probe averaged 2.504 realized bits after one noisy reading, versus 1.801 fixed-first and 1.521 seeded random. Human learning is not measured yet.” | Exact R-09 follow-up sample, seed and limits from `reports/stress_evaluation.md`; the live UI remains two-world. |

## What the recording must communicate

- The learner can choose their own launch. The agent suggests one and explains its computed information value.
- The forecast is visible **before** the observation. The synthetic observation updates the belief.
- An unresolved state is an honest result: the pair is equivalent under standard probes in the noiseless model. The suggested `entry=1, angle=-45, speed=2` launch is outside the current legal 27 and was independently checked to separate the pair.
- The hidden layout is not in ordinary learner responses. Reveal is an explicit end action.
- The prototype has no measured learning gain, teacher pilot or deployed classroom use.

## Review before delivery

The current local capture is produced by `demo/record_demo.py` and is documented in `demo/README.md`. It has no audio track. Watch the exported video with captions and muted, confirm all text is readable, the two lesson modes are distinguishable, and the final review remains on screen long enough to read. Verify the video file or share link from another account/device. The lead supplies the final file or link to the organizer; recording is not submission.
