"""Reproduce bounded product checks with `python -m tools.evaluate_lab`."""

from __future__ import annotations

import hashlib
import json
import random
import subprocess
from pathlib import Path

import numpy as np

from bbx.belief import ExactBelief
from bbx.contracts import Probe, ProbeSpace, SensorConfig
from bbx.family import enumerate_family
from bbx.identify import equivalence_classes
from bbx.selectors import ExpectedInfoGainSelector
from bbx.sim import BoardSimulator
from lab.session import LessonStore


SEED = 2027
SAMPLE_SIZE = 12
ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"


def score(selector, belief, probe, sensor, simulator):
    selected = selector.select(belief, [probe], sensor, simulator.simulate_grid)
    return float(selected.rationale["expected_info_bits"])


def compare_recommendations():
    worlds = enumerate_family()
    probes = ProbeSpace().probes()
    simulator = BoardSimulator()
    sensor = SensorConfig()
    selector = ExpectedInfoGainSelector()
    rng = random.Random(SEED)
    rows = []
    for case in range(SAMPLE_SIZE):
        indices = rng.sample(range(len(worlds)), 2)
        belief = ExactBelief(tuple(worlds[i] for i in indices), simulator.simulate_grid)
        agent = selector.select(belief, probes, sensor, simulator.simulate_grid)
        random_probe = rng.choice(probes)
        row = {
            "case": case + 1,
            "world_indices": indices,
            "agent_bits": float(agent.rationale["expected_info_bits"]),
            "random_bits": score(selector, belief, random_probe, sensor, simulator),
            "fixed_first_bits": score(selector, belief, probes[0], sensor, simulator),
        }
        assert row["agent_bits"] + 1e-9 >= max(row["random_bits"], row["fixed_first_bits"])
        rows.append(row)
    return {
        "seed": SEED,
        "sample_size": SAMPLE_SIZE,
        "protocol": "Twelve seeded, distinct two-world candidate sets sampled from the imported family. Compare expected information gain before any observation: agent's best of 27 legal probes, one seeded random probe, and fixed first probe. This is an internal synthetic comparison, not a learner study.",
        "rows": rows,
        "mean_agent_bits": float(np.mean([r["agent_bits"] for r in rows])),
        "mean_random_bits": float(np.mean([r["random_bits"] for r in rows])),
        "mean_fixed_first_bits": float(np.mean([r["fixed_first_bits"] for r in rows])),
        "agent_strictly_beats_random_cases": sum(r["agent_bits"] > r["random_bits"] + 1e-9 for r in rows),
        "agent_strictly_beats_fixed_cases": sum(r["agent_bits"] > r["fixed_first_bits"] + 1e-9 for r in rows),
    }


def workflow_checks():
    store = LessonStore()
    created = store.create_lesson(seed=SEED)
    token = created["token"]
    state = store.state(token)
    advice = store.recommend(token)
    forecast = store.predict(token, advice["probe"])
    assert "actual" not in forecast
    result = store.submit_probe(token, advice["probe"])
    after = store.state(token)
    for public in (created, state, advice, forecast, result, after):
        encoded = json.dumps(public)
        assert "hidden_world" not in encoded and "features" not in encoded
    assert result["forecast"]["mean"] == forecast["mean"]
    revealed = store.reveal(token)
    assert "features" in revealed["hidden_world"]
    assert revealed["feedback"]["probe_count"] == 1
    return {
        "ordinary_payloads_without_hidden_layout": 6,
        "forecast_saved_before_observation": True,
        "reveal_only_after_explicit_call": True,
        "one_step_trace_in_feedback": True,
    }


def ambiguity_check():
    worlds = enumerate_family()
    pair = (worlds[193], worlds[1194])
    probes = ProbeSpace().probes()
    simulator = BoardSimulator()
    assert equivalence_classes(pair, probes, simulator.simulate_grid) == [[0, 1]]
    store = LessonStore()
    token = store.create_ambiguity_lesson(seed=SEED)["token"]
    limit = store.advise_limit(token)
    assert limit["unresolved"]
    where = limit["extra_measurement"]["where"]
    parts = [float(part.split("=")[1]) for part in where.removeprefix("probe(").removesuffix(")").split(", ")]
    extra = Probe(int(parts[0]), parts[1], parts[2])
    difference = np.abs(simulator.run(pair[0], extra).vector() - simulator.run(pair[1], extra).vector())
    assert bool(np.any(difference > 1e-6))
    return {
        "world_indices": [193, 1194],
        "standard_probes_tested": len(probes),
        "same_noiseless_outputs_on_all_standard_probes": True,
        "suggested_extra_probe": extra.to_dict(),
        "extra_probe_max_channel_difference": float(np.max(difference)),
        "extra_probe_separates_pair": True,
    }


def main():
    report = {
        "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "script_sha256": hashlib.sha256(subprocess.check_output(["git", "show", "HEAD:tools/evaluate_lab.py"], cwd=ROOT)).hexdigest(),
        "uv_lock_sha256": hashlib.sha256((ROOT / "uv.lock").read_bytes()).hexdigest(),
        "command": "python -m tools.evaluate_lab",
        "recommendation_comparison": compare_recommendations(),
        "workflow_checks": workflow_checks(),
        "ambiguity_check": ambiguity_check(),
        "limitations": [
            "All cases are simulated; no human learning or classroom outcome was measured.",
            "The recommendation comparison uses two-world candidate sets and expected information, not diagnosis accuracy or task completion.",
            "The ambiguity check uses noiseless equivalence. The added launch is a suggested extension, not currently a legal learner action.",
            "Sessions are in memory and disappear on server restart.",
        ],
    }
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "lab_evaluation.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    comparison = report["recommendation_comparison"]
    lines = [
        "# BLACK BOX Lab evaluation",
        "",
        f"Source commit: `{report['source_commit']}`. Command: `{report['command']}`. Seed: {SEED}. Sample: {SAMPLE_SIZE} two-world candidate sets.",
        "",
        comparison["protocol"],
        "",
        f"Mean expected information gain (bits): agent {comparison['mean_agent_bits']:.3f}; seeded random {comparison['mean_random_bits']:.3f}; fixed first {comparison['mean_fixed_first_bits']:.3f}.",
        f"Agent strictly exceeded random in {comparison['agent_strictly_beats_random_cases']}/{SAMPLE_SIZE} cases and fixed first in {comparison['agent_strictly_beats_fixed_cases']}/{SAMPLE_SIZE}; remaining cases were ties.",
        "",
        "Public workflow check: six pre-reveal payloads contained no hidden layout; a forecast was saved before observation and the one-step trace appeared on explicit reveal.",
        f"Ambiguity check: worlds 193 and 1194 matched on all {len(ProbeSpace().probes())} standard noiseless launches. Suggested extra launch `{report['ambiguity_check']['suggested_extra_probe']}` separated them in an independent simulator run.",
        "",
        "## Limits",
        "",
        *[f"- {item}" for item in report["limitations"]],
        "",
        "Raw per-case values, script hash and dependency lockfile hash are in `lab_evaluation.json`.",
    ]
    (REPORTS / "lab_evaluation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Wrote reports/lab_evaluation.json and reports/lab_evaluation.md")


if __name__ == "__main__":
    main()
