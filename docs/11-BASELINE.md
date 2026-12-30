# 11 — R-01 imported engine baseline

**Source:** the separate `HACKATHON/MTTWorldModel` repository at commit `b81eeaefd29c357015a33dfddcf145f897444ace`, observed 30 Dec 2026 UTC. It is pre-existing work under the included MIT `LICENSE`. The import copied 58 **tracked** files: `bbx/**`, `tests/**`, `LICENSE`, `pyproject.toml`, and `uv.lock`. It did not copy Git metadata, untracked logs, old submission docs or personal files. The imported code is unchanged in R-01.

**Relevant engine check:** `C:\Users\dealb\Documents\ChatGPT\HACKATHON\MTTWorldModel\.venv\Scripts\python.exe -m pytest -q tests/test_sim.py tests/test_family.py tests/test_belief.py tests/test_selectors.py tests/test_identify.py tests/test_loop.py tests/test_changes.py tests/test_contracts.py` passed on 30 Dec 2026. The test interpreter came from the old project's existing virtual environment because `uv` and system `pytest` are not installed on this machine. A teammate should create their own environment from the copied `pyproject.toml`/`uv.lock`.

**Whole legacy suite limit:** running all imported tests had five failures in `test_amortized`, `test_metrics` (two), `test_surrogate`, and `test_ui`. Those tests read the old project's `docs/RESULTS.md` or expect old presentation content, neither of which belongs in the new Lab docs. They are not Lab product tests. R-02 or R-09 should isolate/replace those assumptions before using the full suite as a new-repo gate. Do not call the entire suite green.

**Next step:** R-02 builds the lesson session/agent seam over this baseline and a fixture for Videx. Old simulator and selector results may be described as prior technical work only. The learner flow and educational benefit need new evaluation.
