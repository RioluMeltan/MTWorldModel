# Khepra — engine seat log

2026-12-30 03:11 UTC · JOIN Khepra · lead requested source-rung setup on new repo.
2026-12-30 03:12 UTC · CLAIM R-01 · branch `r/R-01-source-baseline`.
2026-12-30 03:16 UTC · ACCEPT R-01 · 58 tracked files from source commit `b81eeaefd29c357015a33dfddcf145f897444ace`; relevant engine suite passed using source venv; see `docs/11-BASELINE.md` for command and full-suite caveat.
2026-12-30 03:18 UTC · NOTE R-01 · GitHub connector returned 403 `Resource not accessible by integration` for PR creation; use a recorded fast-forward of the pushed feature branch after checking its head.
2026-12-30 03:20 UTC · DONE R-01 · main pushed at `a0b6913` by fast-forward after PR creation was denied.
2026-12-30 03:21 UTC · CLAIM R-02 · branch `r/R-02-lesson-contract`.
2026-12-30 03:23 UTC · ACCEPT R-02 · `lab.session.LessonStore` plus `tests/test_lab_session.py`; existing project venv `python -m pytest -q tests/test_lab_session.py` passed (2 tests). Web transport, predict and ambiguity advice are later rungs.
2026-12-30 03:27 UTC · CLAIM R-05 · branch `r/R-05-grounded-recommendation`.
2026-12-30 03:28 UTC · ACCEPT R-05 · recommendation now returns computed best and runner-up expected information, gap wording and tie/zero-value wording. `python -m pytest -q tests/test_lab_session.py` passed (4 tests), including informative-vs-useless probe and changed recommendation after observation.
2026-12-30 · ACCEPT R-07 · pre-observation forecast stored in session and completed with actual vector; structurally ambiguous pair 193/1194 labelled unresolved, with an independently checked extra-angle suggestion. Six session tests pass; live browser walkthrough covered start, advice, forecast, observation and explicit reveal.
2026-12-30 · ACCEPT R-09 · generated `reports/lab_evaluation.json` and `.md` from committed script `845f08c`, seed 2027 and 12 two-world cases. Agent mean 1.000 expected bits, random and fixed-first 0.667; boundary and independent ambiguity checks passed. Seven new session tests plus relevant imported engine suite passed. Human learner outcomes and nonbuilder walkthrough remain unmeasured.
2026-12-30 · ACCEPT R-12 · clean local clone of `main` installed in new Python 3.12 virtual environment via `pip install -e . pytest`; lesson and relevant engine test files passed, app started, HTTP smoke passed. Repeated on package commit `f2e5d2f`; built wheel contains both engine and Lab server/UI files. Exact commands and dependency versions in `docs/12-REPRODUCE.md`. No external demo URL was offered.
