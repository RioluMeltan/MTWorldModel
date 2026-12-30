# Nonbuilder learner walkthrough — 30 December 2026

**Reviewer:** Codex, independent of the learner UI implementation. **Environment:** local FastAPI app, Chrome at 1280 × 900, seed 0. This is a functional walkthrough by one reviewer, not a learner study or a usability result.

## Two separable boards

1. Started a new lesson. The sealed board showed two candidates at 50.0% each and 1.00 bit of uncertainty.
2. Asked the agent. It suggested Entry 2, −30°, speed 2, explaining that several tests were tied at about 1.00 expected bit.
3. Requested a forecast. Before the launch, the UI showed exit 9.42 with a 90% interval of 9.34–9.50, speed 1.79 and time 5.05. [Pre-run screenshot](walkthrough-standard-before-run.png).
4. Ran the selected probe. The reading was exit 9.43, speed 1.57, time 5.51, and the UI said the forecast had been recorded before the launch.
5. Revealed the board. The lesson review showed one launch, 0.00 bits remaining, the agent's suggested probe and the saved forecast.

## Two boards standard launches cannot separate

1. Started the ambiguity lesson and asked the agent. The UI said the two boards have the same noiseless result for every standard launch and suggested an added `entry=1, angle=-45, speed=2` measurement outside the 27 legal probes.
2. Forecasted and ran a legal probe, then revealed. The review showed one launch, 1.00 bit remaining and a saved forecast. [Review screenshot](walkthrough-ambiguity-review.png).

The browser displayed no UI error in either flow. Ten ordinary lesson API responses captured during the walkthrough contained no `hidden_world` field; the layout appeared after explicit reveal. This is a narrow check of the captured responses, alongside the broader API boundary checks in `tools/smoke_lab.py` and `reports/lab_evaluation.md`.

**Gate S1:** One teammate who did not implement the UI completed both live lesson modes end to end. This does not establish classroom fit or learning impact.
