# Additional synthetic selector stress check

Command: `python -m tools.evaluate_stress`. Seed: 2027. Sample: 150 cases, 50 each with 4, 8 or 16 candidate worlds.

Uniformly sample distinct public worlds within each candidate set, then sample one hidden world. Compare the agent's best of 27 legal probes with one seeded random probe and the fixed first probe. For each choice, simulate a noisy observation using the same per-case sensor noise seed, update the candidate belief, and measure the one-step entropy reduction. The selector never receives the hidden world. Bootstrap intervals resample the sampled cases and are descriptive, not a population guarantee.

| Candidate worlds | Cases | Agent realized gain | Random realized gain | Fixed-first realized gain | Agent − random, paired mean [bootstrap 95% interval] |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 50 | 1.980 | 1.306 | 1.375 | +0.674 [+0.462, +0.901] |
| 8 | 50 | 2.474 | 1.528 | 1.751 | +0.945 [+0.630, +1.242] |
| 16 | 50 | 3.058 | 1.730 | 2.278 | +1.328 [+0.896, +1.773] |

Equal-size pooled mean realized gain (bits): agent 2.504; seeded random 1.521; fixed first 1.801.
Pooled mean posterior probability on the sampled true world: agent 0.795; random 0.506; fixed first 0.553.
Paired realized gain versus random: +0.983 bits; agent wins 85, ties 53, losses 12 of 150 cases. Bootstrap 95% percentile interval: [+0.792, +1.178] bits.
Paired realized gain versus fixed first: +0.703 bits; agent wins 83, ties 48, losses 19 of 150 cases. Bootstrap 95% percentile interval: [+0.508, +0.886] bits.

## Limits

- All cases are internal simulations drawn from the same model family used by the selector; this is not field diagnosis or a human learning study.
- The live learner app currently presents only two-world lessons; larger candidate sets here test the engine, not a deployed learner experience.
- One seeded random probe per case is a limited baseline. The bootstrap intervals describe variability across the sampled cases, not external generalization.
- The expected-information objective uses a noiseless-outcome approximation under the Gaussian sensor model; realized gains use noisy observations.

Raw cases, expected scores, script hash and dependency lock hash are in `stress_evaluation.json`.
