"""R-02 public lesson seam and truth boundary."""

import json

import pytest

from lab.session import LessonStore
from bbx.belief import ExactBelief
from bbx.contracts import Probe, ProbeSpace, SensorConfig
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


def test_forecast_is_saved_before_observation_and_completed_after():
    store = LessonStore()
    public = store.create_lesson(seed=3)
    token, probe = public["token"], public["legal_probes"][0]
    prediction = store.predict(token, probe)
    assert "actual" not in prediction
    assert prediction == store.predict(token, probe)
    result = store.submit_probe(token, probe)
    assert result["forecast"]["mean"] == prediction["mean"]
    assert result["forecast"]["actual"] == pytest.approx([result["observation"][name] for name in ("exit_x", "exit_speed", "flight_time")])
    assert "features" not in json.dumps(prediction)
    with pytest.raises(ValueError, match="already used"):
        store.predict(token, probe)


def test_ambiguous_lesson_and_extra_probe_are_verified_independently():
    store = LessonStore()
    public = store.create_ambiguity_lesson(seed=3)
    token = public["token"]
    limit = store.advise_limit(token)
    assert limit["unresolved"] is True
    assert "every standard launch" in limit["reason"]
    assert limit["extra_measurement"]["info_bits"] > 0
    pair = (enumerate_family()[193], enumerate_family()[1194])
    sim = BoardSimulator()
    for probe in ProbeSpace().probes():
        assert sim.run(pair[0], probe).vector() == pytest.approx(sim.run(pair[1], probe).vector(), abs=1e-6)
    # Independently parse the advisor's proposed launch and compare the simulator outputs.
    suggestion = limit["extra_measurement"]["where"]
    entry, angle, speed = (float(part.split("=")[1]) for part in suggestion.removeprefix("probe(").removesuffix(")").split(", "))
    extra = Probe(int(entry), angle, speed)
    assert sim.run(pair[0], extra).vector() != pytest.approx(sim.run(pair[1], extra).vector(), abs=1e-6)
    assert "features" not in json.dumps(limit)
    store.reveal(token)
    with pytest.raises(ValueError, match="lesson ended"):
        store.predict(token, public["legal_probes"][0])


def test_four_world_lesson_needs_two_grounded_agent_choices():
    store = LessonStore()
    public = store.create_four_world_lesson(seed=0)
    token = public["token"]
    before = store.state(token)
    assert before["candidate_count"] == 4
    assert before["entropy_bits"] == pytest.approx(2.0)
    for expected_before, expected_after in ((2.0, 1.0), (1.0, 0.0)):
        advice = store.recommend(token)
        assert advice["expected_info_bits"] > 0
        assert advice["expected_info_bits"] <= expected_before
        forecast = store.predict(token, advice["probe"])
        result = store.submit_probe(token, advice["probe"])
        assert "hidden_world" not in json.dumps((public, before, advice, forecast, result))
        assert result["forecast"]["mean"] == forecast["mean"]
        assert result["entropy_bits"] == pytest.approx(expected_after, abs=1e-6)
        before = store.state(token)
    revealed = store.reveal(token)
    assert revealed["feedback"]["probe_count"] == 2
    assert "features" in revealed["hidden_world"]


def test_reveal_feedback_preserves_probe_and_advice_trace():
    store = LessonStore()
    public = store.create_lesson(seed=4)
    token = public["token"]
    advice = store.recommend(token)
    store.predict(token, advice["probe"])
    store.submit_probe(token, advice["probe"])
    other = next(probe for probe in public["legal_probes"] if probe != advice["probe"])
    store.submit_probe(token, other)
    revealed = store.reveal(token)
    assert revealed["feedback"]["probe_count"] == 2
    assert "candidate" in revealed["feedback"]["conclusion"]
    assert revealed["observations"][0]["recommendation"] == advice
    assert revealed["observations"][0]["forecast"] is not None
    assert revealed["observations"][1]["recommendation"] is None
    assert revealed["observations"][1]["forecast"] is None
