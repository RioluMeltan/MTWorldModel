# Fixed four-board lesson walkthrough

This is one reproducible synthetic learner path, not a student study or an average result. The default browser mode uses `scenario=four` with seed 0. The four public candidate boards are family indices 692, 975, 534 and 300; the hidden board is index 692. The hidden layout stays in the session until explicit reveal.

| Step | Agent-selected legal launch | Expected gain before reading | Model uncertainty after reading |
| --- | --- | --- | --- |
| Start | — | — | 2.00 bits (four equal candidates) |
| 1 | entry 0, angle −30°, speed 2 | 1.50 bits | 1.00 bit |
| 2 | entry 0, angle +30°, speed 2 | 1.00 bit | 0.00 bits |

At each step, the forecast is saved before the sensor observation. The review reports both launch choices and both agent suggestions. The fixed path demonstrates that the recommendation is recomputed after an observation; it does not establish effectiveness across lessons or educational benefit.

## Checks

- `.venv/Scripts/python.exe -m pytest tests/test_lab_session.py -q`: 8 passed. The new test checks candidate count, the 2 → 1 → 0 bit path, two positive computed advice scores, prospective forecasts, two trace entries and no hidden layout in ordinary responses.
- `.venv/Scripts/python.exe tools/smoke_lab.py` against local uvicorn: passed. The HTTP path checks both launches, saved forecasts, ambiguity, reveal, and the hidden-state boundary.
- Chrome Playwright walkthrough at 375 and 1280 px: both passed with four bars, two scored recommendations, two forecasts and readings, two-step review, zero page errors and no horizontal overflow. Screenshots: [375 px review](four-world-375-review.png), [1280 px review](four-world-1280-review.png), [1280 px second advice](four-world-1280-second-advice.png).
- Regression browser checks for the original standard and ambiguity lessons also passed at 375 and 1280 px with scored advice, forecast, outcome, reveal and no page error.

The 150-case 4/8/16-world result in [the stress report](stress_evaluation.md) is a separate engine comparison after one noisy reading. Its 8- and 16-world sets are not live learner modes. No human learning outcome has been measured.
