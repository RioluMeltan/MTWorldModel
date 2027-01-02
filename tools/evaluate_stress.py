"""One-step synthetic stress check for the Lab selector; run as a module.

    python -m tools.evaluate_stress

The live learner lesson remains a two-world lesson. This check asks whether the
same agent selector behaves sensibly on larger public candidate sets, with a
sampled hidden world and a noisy observation after the selected launch.
"""

from __future__ import annotations

import hashlib
import json
import random
import subprocess
from pathlib import Path

import numpy as np

from bbx.belief import ExactBelief
from bbx.contracts import ProbeSpace, SensorConfig
from bbx.family import enumerate_family
from bbx.selectors import ExpectedInfoGainSelector
from bbx.sim import BoardSimulator


ROOT = Path(__file__).resolve().parents[1]
SEED = 2027
SIZES = (4, 8, 16)
CASES_PER_SIZE = 50
BOOTSTRAP_DRAWS = 2000


def summarize(rows):
    def mean(metric, strategy):
        return float(np.mean([row[strategy][metric] for row in rows]))

    def paired(comparator):
        differences = np.array(
            [row["agent"]["realized_gain_bits"] - row[comparator]["realized_gain_bits"]
             for row in rows],
            dtype=float,
        )
        rng = np.random.default_rng(SEED + len(rows) + (1 if comparator == "random" else 2))
        draws = rng.choice(differences, size=(BOOTSTRAP_DRAWS, len(rows)), replace=True).mean(axis=1)
        return {
            "mean_difference_bits": float(differences.mean()),
            "bootstrap_95_percentile_interval_bits": [float(np.quantile(draws, 0.025)),
                                                       float(np.quantile(draws, 0.975))],
            "agent_wins": int(np.sum(differences > 1e-9)),
            "ties": int(np.sum(np.abs(differences) <= 1e-9)),
            "agent_losses": int(np.sum(differences < -1e-9)),
        }

    return {
        "cases": len(rows),
        "means": {
            strategy: {
                "expected_gain_bits": mean("expected_gain_bits", strategy),
                "realized_gain_bits": mean("realized_gain_bits", strategy),
                "true_world_posterior": mean("true_world_posterior", strategy),
            }
            for strategy in ("agent", "random", "fixed_first")
        },
        "paired_realized_gain_vs_random": paired("random"),
        "paired_realized_gain_vs_fixed_first": paired("fixed_first"),
    }


def evaluate():
    worlds = enumerate_family()
    probes = ProbeSpace().probes()
    simulator = BoardSimulator()
    sensor = SensorConfig()
    selector = ExpectedInfoGainSelector()
    # Cache the public world/probe grid so every strategy gets the same model.
    grid = simulator.simulate_grid(worlds, probes)
    world_index = {world: i for i, world in enumerate(worlds)}
    probe_index = {probe: i for i, probe in enumerate(probes)}

    def public_predictor(candidate_worlds, candidate_probes):
        indices = [world_index[world] for world in candidate_worlds]
        actions = [probe_index[probe] for probe in candidate_probes]
        return grid[np.ix_(indices, actions)]

    rng = random.Random(SEED)
    rows = []
    for size in SIZES:
        for case in range(CASES_PER_SIZE):
            indices = rng.sample(range(len(worlds)), size)
            candidates = tuple(worlds[i] for i in indices)
            hidden_position = rng.randrange(size)
            hidden = candidates[hidden_position]
            belief = ExactBelief(candidates, public_predictor)
            agent = selector.select(belief, probes, sensor, public_predictor)
            choices = {"agent": agent.probe, "random": rng.choice(probes), "fixed_first": probes[0]}
            result = {"size": size, "case": case + 1, "world_indices": indices,
                      "hidden_position": hidden_position}
            noise_seed = SEED * 100000 + size * 1000 + case
            for strategy, probe in choices.items():
                expected = selector.select(belief, [probe], sensor, public_predictor)
                # Common random numbers make the three observed readings paired.
                clean = simulator.run(hidden, probe)
                observed = sensor.corrupt(clean, simulator.board, np.random.default_rng(noise_seed))
                updated = belief.update(probe, observed, sensor)
                result[strategy] = {
                    "probe": probe.to_dict(),
                    "expected_gain_bits": float(expected.rationale["expected_info_bits"]),
                    "realized_gain_bits": float(belief.entropy() - updated.entropy()),
                    "true_world_posterior": float(updated.posterior()[hidden_position]),
                }
            assert result["agent"]["expected_gain_bits"] + 1e-9 >= max(
                result["random"]["expected_gain_bits"], result["fixed_first"]["expected_gain_bits"]
            )
            rows.append(result)
    return rows


def main():
    rows = evaluate()
    report = {
        "source_parent_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "uv_lock_sha256": hashlib.sha256((ROOT / "uv.lock").read_bytes()).hexdigest(),
        "command": "python -m tools.evaluate_stress",
        "seed": SEED,
        "candidate_set_sizes": list(SIZES),
        "cases_per_size": CASES_PER_SIZE,
        "protocol": "Uniformly sample distinct public worlds within each candidate set, then sample one hidden world. Compare the agent's best of 27 legal probes with one seeded random probe and the fixed first probe. For each choice, simulate a noisy observation using the same per-case sensor noise seed, update the candidate belief, and measure the one-step entropy reduction. The selector never receives the hidden world. Bootstrap intervals resample the sampled cases and are descriptive, not a population guarantee.",
        "summary_by_size": {str(size): summarize([row for row in rows if row["size"] == size]) for size in SIZES},
        "pooled_summary": summarize(rows),
        "rows": rows,
        "limitations": [
            "All cases are internal simulations drawn from the same model family used by the selector; this is not field diagnosis or a human learning study.",
            "The live learner app currently presents only two-world lessons; larger candidate sets here test the engine, not a deployed learner experience.",
            "One seeded random probe per case is a limited baseline. The bootstrap intervals describe variability across the sampled cases, not external generalization.",
            "The expected-information objective uses a noiseless-outcome approximation under the Gaussian sensor model; realized gains use noisy observations.",
        ],
    }
    out = ROOT / "reports"
    (out / "stress_evaluation.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Additional synthetic selector stress check",
        "",
        f"Command: `{report['command']}`. Seed: {SEED}. Sample: {len(rows)} cases, {CASES_PER_SIZE} each with 4, 8 or 16 candidate worlds.",
        "",
        report["protocol"],
        "",
        "| Candidate worlds | Cases | Agent realized gain | Random realized gain | Fixed-first realized gain | Agent − random, paired mean [bootstrap 95% interval] |",
        "| ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for size in SIZES:
        summary = report["summary_by_size"][str(size)]
        means = summary["means"]
        paired = summary["paired_realized_gain_vs_random"]
        lo, hi = paired["bootstrap_95_percentile_interval_bits"]
        lines.append(
            f"| {size} | {summary['cases']} | {means['agent']['realized_gain_bits']:.3f} | "
            f"{means['random']['realized_gain_bits']:.3f} | {means['fixed_first']['realized_gain_bits']:.3f} | "
            f"{paired['mean_difference_bits']:+.3f} [{lo:+.3f}, {hi:+.3f}] |"
        )
    pooled = report["pooled_summary"]
    pmeans = pooled["means"]
    random_pair = pooled["paired_realized_gain_vs_random"]
    fixed_pair = pooled["paired_realized_gain_vs_fixed_first"]
    lines += [
        "",
        f"Equal-size pooled mean realized gain (bits): agent {pmeans['agent']['realized_gain_bits']:.3f}; seeded random {pmeans['random']['realized_gain_bits']:.3f}; fixed first {pmeans['fixed_first']['realized_gain_bits']:.3f}.",
        f"Pooled mean posterior probability on the sampled true world: agent {pmeans['agent']['true_world_posterior']:.3f}; random {pmeans['random']['true_world_posterior']:.3f}; fixed first {pmeans['fixed_first']['true_world_posterior']:.3f}.",
        f"Paired realized gain versus random: {random_pair['mean_difference_bits']:+.3f} bits; agent wins {random_pair['agent_wins']}, ties {random_pair['ties']}, losses {random_pair['agent_losses']} of {len(rows)} cases. Bootstrap 95% percentile interval: [{random_pair['bootstrap_95_percentile_interval_bits'][0]:+.3f}, {random_pair['bootstrap_95_percentile_interval_bits'][1]:+.3f}] bits.",
        f"Paired realized gain versus fixed first: {fixed_pair['mean_difference_bits']:+.3f} bits; agent wins {fixed_pair['agent_wins']}, ties {fixed_pair['ties']}, losses {fixed_pair['agent_losses']} of {len(rows)} cases. Bootstrap 95% percentile interval: [{fixed_pair['bootstrap_95_percentile_interval_bits'][0]:+.3f}, {fixed_pair['bootstrap_95_percentile_interval_bits'][1]:+.3f}] bits.",
        "",
        "## Limits",
        "",
        *[f"- {item}" for item in report["limitations"]],
        "",
        "Raw cases, expected scores, script hash and dependency lock hash are in `stress_evaluation.json`.",
    ]
    (out / "stress_evaluation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote stress evaluation for {len(rows)} cases")


if __name__ == "__main__":
    main()
