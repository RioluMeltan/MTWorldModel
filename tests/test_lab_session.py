"""R-02 public lesson seam and truth boundary."""

import json

import pytest

from lab.session import LessonStore
from bbx.belief import ExactBelief
from bbx.contracts import ProbeSpace, SensorConfig
from bbx.family import enumerate_family
from bbx.selectors import ExpectedInfoGainSelector
from bbx.sim import BoardSimulator


def test_fixture_lesson_keeps_truth_private_until_reveal():
    store = LessonStore()
    public = store.create_lesson(seed=3)
    token = public["token"]
    assert len(public["legal_probes"]) == 27
    before = store.state(token)
    advice = store.recommend(token)
    after = store.submit_probe(token, advice["probe"])
    for response in (public, before, advice, after, store.state(token)):
        assert "features" not in json.dumps(response)
        assert "hidden_world" not in json.dumps(response)
    assert after["probe_count"] == 1
    assert "features" in store.reveal(token)["hidden_world"]


def test_rejects_illegal_and_repeated_probes():
    store = LessonStore()
    public = store.create_lesson()
    token = public["token"]
    with pytest.raises(ValueError, match="outside"):
        store.submit_probe(token, {"entry": 99, "angle": 0, "speed": 3})
    probe = public["legal_probes"][0]
    store.submit_probe(token, probe)
    with pytest.raises(ValueError, match="already used"):
        store.submit_probe(token, probe)


def test_recommendation_scores_real_alternatives_and_updates():
    worlds = tuple(enumerate_family()[:2])
    store = LessonStore()
    token = store.create_lesson(seed=2, worlds=worlds)["token"]
    advice = store.recommend(token)
    assert advice["expected_info_bits"] > 0
    assert advice["expected_info_bits"] >= advice["alternative_expected_info_bits"]
    assert f'{advice["expected_info_bits"]:.2f}' in advice["reason"]
    store.submit_probe(token, advice["probe"])
    next_advice = store.recommend(token)
    assert next_advice["probe"] != advice["probe"]


def test_noninformative_probe_and_tie_wording():
    worlds = tuple(enumerate_family()[:2])
    sim = BoardSimulator()
    p = ProbeSpace().probes()
    assert sim.run(worlds[0], p[0]).vector().tolist() == sim.run(worlds[1], p[0]).vector().tolist()
    assert sim.run(worlds[0], p[9]).vector().tolist() != sim.run(worlds[1], p[9]).vector().tolist()
    belief = ExactBelief(worlds, sim.simulate_grid)
    selector = ExpectedInfoGainSelector()
    useless = selector.select(belief, [p[0]], SensorConfig(), sim.simulate_grid)
    useful = selector.select(belief, [p[9]], SensorConfig(), sim.simulate_grid)
    assert useless.rationale["expected_info_bits"] == pytest.approx(0)
    assert useful.rationale["expected_info_bits"] > useless.rationale["expected_info_bits"]
    store = LessonStore()
    token = store.create_lesson(seed=1, worlds=(worlds[0], worlds[0]))["token"]
    advice = store.recommend(token)
    assert advice["expected_info_bits"] == pytest.approx(0)
    assert advice["tied"] is True
    assert "No remaining legal test" in advice["reason"]
