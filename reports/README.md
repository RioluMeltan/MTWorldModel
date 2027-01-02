# Evidence reports

The [Lab evaluation](lab_evaluation.md) is the original 12-case two-world check, truth-boundary check and ambiguity check. Regenerate it with `python -m tools.evaluate_lab`.

The [selector stress check](stress_evaluation.md) adds 150 one-step cases with 4, 8 and 16 candidate worlds and noisy observations. Regenerate it with `python -m tools.evaluate_stress`. Each report has a JSON companion containing raw cases and reproducibility hashes. Neither measures human learning.
