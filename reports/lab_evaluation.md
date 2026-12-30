# BLACK BOX Lab evaluation

Source commit: `845f08c8a9ff615e95c1e5655db498636021988d`. Command: `python -m tools.evaluate_lab`. Seed: 2027. Sample: 12 two-world candidate sets.

Twelve seeded, distinct two-world candidate sets sampled from the imported family. Compare expected information gain before any observation: agent's best of 27 legal probes, one seeded random probe, and fixed first probe. This is an internal synthetic comparison, not a learner study.

Mean expected information gain (bits): agent 1.000; seeded random 0.667; fixed first 0.667.
Agent strictly exceeded random in 4/12 cases and fixed first in 4/12; remaining cases were ties.

Public workflow check: six pre-reveal payloads contained no hidden layout; a forecast was saved before observation and the one-step trace appeared on explicit reveal.
Ambiguity check: worlds 193 and 1194 matched on all 27 standard noiseless launches. Suggested extra launch `{'entry': 1, 'angle': -45.0, 'speed': 2.0}` separated them in an independent simulator run.

## Limits

- All cases are simulated; no human learning or classroom outcome was measured.
- The recommendation comparison uses two-world candidate sets and expected information, not diagnosis accuracy or task completion.
- The ambiguity check uses noiseless equivalence. The added launch is a suggested extension, not currently a legal learner action.
- Sessions are in memory and disappear on server restart.

Raw per-case values, script hash and dependency lockfile hash are in `lab_evaluation.json`.
