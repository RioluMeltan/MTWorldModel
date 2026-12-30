# 12 — Reproduce the Lab from a clean clone

Run these commands from a fresh checkout of [RioluMeltan/MTWorldModel](https://github.com/RioluMeltan/MTWorldModel). The app uses Python 3.11+ and runs locally; it does not need an API key, account, learner data or hosted service. Sessions live only in server memory.

## Windows PowerShell, verified path

```powershell
git clone https://github.com/RioluMeltan/MTWorldModel.git
Set-Location MTWorldModel
python -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install -e . pytest
& '.\.venv\Scripts\python.exe' -m pytest -q tests/test_lab_session.py tests/test_sim.py tests/test_family.py tests/test_belief.py tests/test_selectors.py tests/test_identify.py tests/test_loop.py tests/test_changes.py tests/test_contracts.py
& '.\.venv\Scripts\python.exe' -m uvicorn lab.web:app --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765/`. In a second PowerShell window, from the same checkout:

```powershell
& '.\.venv\Scripts\python.exe' tools/smoke_lab.py
& '.\.venv\Scripts\python.exe' -m tools.evaluate_lab
```

The evaluation command writes `reports/lab_evaluation.json` and `.md` for the **current checkout**. It includes the current commit, script hash and `uv.lock` hash. The committed report was generated from the source commit shown inside it; rerunning on a later commit changes that metadata but should reproduce the seeded comparison values unless code or dependencies change.

If `uv` is available, `uv sync --locked` uses the included `uv.lock`, then `uv run python -m pytest ...` and `uv run uvicorn lab.web:app --host 127.0.0.1 --port 8765` are alternatives. The Windows pip route above was the one exercised in a clean clone; pip resolves versions allowed by `pyproject.toml` and does not enforce `uv.lock`.

## Verification record

- Clean local clone of `main` at `c4801e4` on 30 Dec 2026; Python 3.12 virtual environment created from scratch. `pip install -e . pytest` succeeded with `numpy 2.6.0`, `fastapi 0.170.4`, `uvicorn 0.58.0` and `pytest 9.2.0` among the installed packages.
- The nine-file lesson and relevant engine test command above passed. The app started with Uvicorn on `127.0.0.1:8765`; `tools/smoke_lab.py` passed recommendation, forecast, observation, ambiguity, belief update and truth-boundary checks.
- The imported *whole* legacy suite is not a Lab gate: five old tests depend on source-project docs or presentation material that was deliberately not imported. See [baseline record](11-BASELINE.md).
- At `f2e5d2f`, the updated package was fetched into the temporary clean clone, reinstalled, and the same test and HTTP smoke commands passed. A built wheel was inspected: `bbx/belief.py`, `lab/session.py`, `lab/web.py` and `lab/ui/index.html` were present. No external demo link has been offered, so no public-link check was possible.

## Shareable artifacts

The repository contains source, tests, slide outline, video capture guide and evaluation. `tools/package_handoff.py` creates a ZIP with tracked project files plus the fixed prior-work reference snapshot. Its `MANIFEST.json` records both commits and per-file SHA-256 hashes. The ZIP excludes Git history and private application data. The ZIP is a teammate handoff, not the official proposal or demo video.
