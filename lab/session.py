"""R-02 session seam: public lesson actions around private simulated truth.

This module has no web transport. A later API layer owns token/session persistence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

import numpy as np

from bbx.belief import ExactBelief, complete_counterfactual, predict_counterfactual
from bbx.contracts import Probe, ProbeSpace, SensorConfig, WorldSpec
from bbx.family import enumerate_family
from bbx.identify import equivalence_classes, sensor_advisor, unresolved
from bbx.selectors import ExpectedInfoGainSelector
from bbx.sim import BoardSimulator


@dataclass
class _Session:
    # Never serialize this object to a learner or inference client.
    hidden: WorldSpec
    worlds: tuple[WorldSpec, ...]
    belief: ExactBelief
    rng: np.random.Generator
    history: list[dict] = field(default_factory=list)
    predictions: dict[Probe, dict] = field(default_factory=dict)
    advice: dict[int, dict] = field(default_factory=dict)
    revealed: bool = False


class LessonStore:
    """In-memory prototype store with opaque tokens and JSON-ready public responses."""

    def __init__(self) -> None:
        self._sessions: dict[str, _Session] = {}
        self._sim = BoardSimulator()
        self._sensor = SensorConfig()
        self._probes = ProbeSpace().probes()
        self._selector = ExpectedInfoGainSelector()

    def create_lesson(
        self,
        seed: int = 0,
        *,
        worlds: tuple[WorldSpec, ...] | None = None,
        hidden_index: int = 0,
    ) -> dict:
        """Create a small deterministic fixture; R-05 will define a full lesson catalog."""
        candidates = worlds if worlds is not None else tuple(enumerate_family()[:2])
        if len(candidates) < 2 or not 0 <= hidden_index < len(candidates):
            raise ValueError("lesson needs at least two candidates and a valid hidden index")
        token = uuid4().hex
        self._sessions[token] = _Session(
            hidden=candidates[hidden_index],
            worlds=candidates,
            belief=ExactBelief(candidates, self._sim.simulate_grid),
            rng=np.random.default_rng(seed),
        )
        return {"token": token, "task": "Investigate the hidden board", "legal_probes": [p.to_dict() for p in self._probes]}

    def create_ambiguity_lesson(self, seed: int = 0) -> dict:
        """Known pair identical under all standard launches but split by an added angle."""
        family = enumerate_family()
        result = self.create_lesson(seed, worlds=(family[193], family[1194]))
        result["task"] = "Investigate a board that may be unidentifiable with standard launches"
        return result

    def create_four_world_lesson(self, seed: int = 0) -> dict:
        """Fixed four-candidate fixture whose agent path needs two useful launches."""
        family = enumerate_family()
        indices = (692, 975, 534, 300)
        result = self.create_lesson(seed, worlds=tuple(family[index] for index in indices))
        result["task"] = "Compare four candidate boards over multiple launches"
        return result

    def state(self, token: str) -> dict:
        session = self._sessions[token]
        weights = session.belief.posterior()
        return {
            "observations": list(session.history),
            "candidate_count": len(session.worlds),
            "candidate_probabilities": [float(weight) for weight in weights],
            "entropy_bits": session.belief.entropy(),
            "revealed": session.revealed,
            "limit": self.advise_limit(token),
        }

    def recommend(self, token: str) -> dict:
        session = self._sessions[token]
        if session.revealed:
            raise ValueError("lesson ended")
        unused = [p for p in self._probes if p.to_dict() not in [h["probe"] for h in session.history]]
        if not unused:
            raise ValueError("no legal probes remain")
        choice = self._selector.select(session.belief, unused, self._sensor, self._sim.simulate_grid)
        bits = float(choice.rationale["expected_info_bits"])
        alternatives = [p for p in unused if p != choice.probe]
        runner_up = self._selector.select(session.belief, alternatives, self._sensor, self._sim.simulate_grid) if alternatives else None
        other_bits = float(runner_up.rationale["expected_info_bits"]) if runner_up else None
        tied = other_bits is not None and abs(bits - other_bits) < 1e-6
        if bits < 1e-6:
            reason = "No remaining legal test is expected to reduce uncertainty under the current model."
        elif other_bits is None:
            reason = f"This is the last legal test; expected uncertainty reduction is {bits:.2f} bits."
        elif tied:
            reason = f"Several tests are tied at about {bits:.2f} bits of expected uncertainty reduction."
        else:
            reason = f"This test has the highest expected uncertainty reduction: {bits:.2f} bits, versus {other_bits:.2f} bits for the next option."
        response = {
            "probe": choice.probe.to_dict(),
            "expected_info_bits": bits,
            "alternative_probe": runner_up.probe.to_dict() if runner_up else None,
            "alternative_expected_info_bits": other_bits,
            "tied": tied,
            "reason": reason,
        }
        session.advice[len(session.history)] = response
        return response

    def predict(self, token: str, probe: dict) -> dict:
        session = self._sessions[token]
        if session.revealed:
            raise ValueError("lesson ended")
        selected = Probe.from_dict(probe)
        if selected not in self._probes:
            raise ValueError("probe is outside the legal lesson space")
        if any(h["probe"] == selected.to_dict() for h in session.history):
            raise ValueError("probe was already used")
        if selected not in session.predictions:
            session.predictions[selected] = predict_counterfactual(session.belief, selected, self._sim.simulate_grid, self._sensor)
        return dict(session.predictions[selected])

    def advise_limit(self, token: str) -> dict:
        session = self._sessions[token]
        classes = equivalence_classes(session.worlds, self._probes, self._sim.simulate_grid)
        group = unresolved(session.belief, classes)
        if not group:
            return {"unresolved": False, "reason": "The candidate worlds can be separated by at least one standard launch.", "extra_measurement": None}
        options = sensor_advisor(session.worlds, self._probes, self._sim.simulate_grid, group)
        return {
            "unresolved": True,
            "reason": f"These {len(group)} candidate worlds produce the same noiseless result for every standard launch. More standard launches cannot distinguish them.",
            "extra_measurement": options[0] if options else None,
        }

    def submit_probe(self, token: str, probe: dict) -> dict:
        session = self._sessions[token]
        if session.revealed:
            raise ValueError("lesson ended")
        selected = Probe.from_dict(probe)
        if selected not in self._probes:
            raise ValueError("probe is outside the legal lesson space")
        if any(h["probe"] == selected.to_dict() for h in session.history):
            raise ValueError("probe was already used")
        # The hidden world is used only here, on the simulator side of the boundary.
        actual = self._sim.run(session.hidden, selected)
        observed = self._sensor.corrupt(actual, self._sim.board, session.rng)
        session.belief = session.belief.update(selected, observed, self._sensor)
        forecast = session.predictions.pop(selected, None)
        completed = complete_counterfactual(forecast, observed) if forecast else None
        entry = {
            "probe": selected.to_dict(),
            "observation": observed.to_dict(),
            "forecast": completed,
            "recommendation": session.advice.pop(len(session.history), None),
        }
        session.history.append(entry)
        return {
            "observation": observed.to_dict(),
            "entropy_bits": session.belief.entropy(),
            "candidate_probabilities": [float(weight) for weight in session.belief.posterior()],
            "probe_count": len(session.history),
            "forecast": completed,
            "limit": self.advise_limit(token),
        }

    def reveal(self, token: str) -> dict:
        session = self._sessions[token]
        session.revealed = True
        weights = session.belief.posterior()
        favored = int(np.argmax(weights))
        limit = self.advise_limit(token)
        conclusion = (
            limit["reason"] if limit["unresolved"] else
            f"Current evidence most favors candidate {favored + 1} at {float(weights[favored]) * 100:.1f}%. This is a model-based conclusion, not certainty."
        )
        return {
            "hidden_world": session.hidden.to_dict(),
            "observations": list(session.history),
            "feedback": {
                "probe_count": len(session.history),
                "entropy_bits": session.belief.entropy(),
                "candidate_probabilities": [float(weight) for weight in weights],
                "conclusion": conclusion,
                "limit": limit,
            },
        }
