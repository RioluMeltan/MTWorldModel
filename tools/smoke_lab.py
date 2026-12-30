"""HTTP smoke check for a running local BLACK BOX Lab server."""

import json
import urllib.request


BASE = "http://127.0.0.1:8765"


def call(path, method="GET", data=None):
    payload = json.dumps(data).encode() if data is not None else None
    request = urllib.request.Request(
        BASE + path,
        data=payload,
        method=method,
        headers={"Content-Type": "application/json"} if payload else {},
    )
    with urllib.request.urlopen(request, timeout=5) as response:
        return json.load(response)


def main():
    created = call("/api/lessons?seed=2", "POST")
    token = created["token"]
    before = call(f"/api/lessons/{token}")
    advice = call(f"/api/lessons/{token}/recommend")
    result = call(f"/api/lessons/{token}/probe", "POST", advice["probe"])
    after = call(f"/api/lessons/{token}")
    for response in (created, before, advice, result, after):
        text = json.dumps(response)
        assert "hidden_world" not in text and "features" not in text
    assert result["probe_count"] == 1
    assert before["candidate_probabilities"] != after["candidate_probabilities"]
    assert "features" in call(f"/api/lessons/{token}/reveal", "POST")["hidden_world"]
    print("HTTP smoke passed: recommendation, observation, belief update, and reveal boundary")


if __name__ == "__main__":
    main()
