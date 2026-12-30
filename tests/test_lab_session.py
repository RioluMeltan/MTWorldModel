"""R-02 public lesson seam and truth boundary."""

import json

import pytest

from lab.session import LessonStore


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
