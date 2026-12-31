# Proposal production

Rho creates `outline.md` in R-04 and the deck in R-10.

- `outline.md` — slide-by-slide map from the organizer requirements to slides and evidence sources (R-04).
- `BLACK-BOX-Lab-proposal.pptx` — 8-slide, 16:9 proposal draft built from the outline (R-10). Speaker notes carry the evidence source for each slide.
- `build_deck.py` — rebuilds the deck; needs any Python with `python-pptx`.
- `assets/` — screenshots captured from the live lesson (`uv run uvicorn lab.web:app`, seed 0, 1320 px desktop width).

The organizer confirmed **Barmp** in the **Open Challenge - Student Stream**; the cover now reflects that category. Before export, fill the human team affiliations and individual roles, verify every member's active-student status privately, and check every claim against `reports/lab_evaluation.md` and `docs/11-BASELINE.md`. The lead reviews each factual claim before submission. The briefing allows a PPT/PDF proposal of at most 10 pages and 10 MB; this draft has eight slides. Never add the application ID, student documents or personal contact details.

The independent technical and wording pass is in `reports/proposal_claim_audit.md`; it does not replace lead approval.
