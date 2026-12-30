# Proposal production

Rho creates `outline.md` in R-04 and the deck in R-10.

- `outline.md` — slide-by-slide map from the organizer requirements to slides and evidence sources (R-04).
- `BLACK-BOX-Lab-proposal.pptx` — 8-slide, 16:9 proposal draft built from the outline (R-10). Speaker notes carry the evidence source for each slide.
- `build_deck.py` — rebuilds the deck; needs any Python with `python-pptx`.
- `assets/` — screenshots captured from the live lesson (`uv run uvicorn lab.web:app`, seed 0, 1320 px desktop width).

Before export: fill the team affiliations and individual roles from the lead (team name **Barmp** is in), confirm the entry category, and check every claim against `reports/lab_evaluation.md` and `docs/11-BASELINE.md`. The lead reviews each factual claim before submission. The cover deliberately omits an unconfirmed Student Group label. Never add the application ID, student documents or personal contact details.

The independent technical and wording pass is in `reports/proposal_claim_audit.md`; it does not replace lead approval.
