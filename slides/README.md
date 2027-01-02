# Proposal production

Rho creates `outline.md` in R-04 and the deck in R-10.

- `outline.md` — slide-by-slide map from the organizer requirements to slides and evidence sources (R-04).
- `BLACK-BOX-Lab-proposal.pptx` — 8-slide, 16:9 proposal draft built from the outline (R-10). Speaker notes carry the evidence source for each slide.
- `build_deck.py` — rebuilds the deck; needs any Python with `python-pptx`.
- `capture_assets.py` — replays both lesson modes in a local Chromium browser and refreshes the eight live screenshots; needs Playwright and a running local server.
- `assets/` — screenshots captured from the live lesson (`uv run uvicorn lab.web:app`, seed 0, 1320 px desktop width), plus the original conceptual cover illustration.

The visual pass uses original conceptual cover art with editable title text, readable detail crops from the real lesson on slides 3 and 5, an editable bar comparison on slide 6, and simpler layouts across the deck. The cover art illustrates uncertainty; it is not a simulator screenshot or measured result. Rebuild with `build_deck.py` after changing the shared design. The current app now shows scored advice and the uncertainty change after a launch; the live screenshots were refreshed on 2 January. Slide 6 uses the new 150-case engine stress check, not the two-world learner check. The older MP4 still needs recapture before final submission. The builder needs `python-pptx` and Pillow.

The organizer confirmed **Barmp** in the **Open Challenge - Student Stream**; the cover now reflects that category. Before export, replace the human-member placeholder on slide 8 and the team line on slide 1 with confirmed names, affiliations and actual contributions. Verify every member's active-student status privately, and check every claim against `reports/lab_evaluation.md` and `docs/11-BASELINE.md`. The lead reviews each factual claim before submission. The briefing allows a PPT/PDF proposal of at most 10 pages and 10 MB; this draft has eight slides. Never add the application ID, student documents or personal contact details.

The named agent seats in `AGENTS.md` are workflow labels, not human entrants. Slide 8 now labels AI tools separately. Editing the PPTX directly is fine for the final human roster; rebuilding with `build_deck.py` afterward will restore its placeholder unless the confirmed text is also added to the source privately.

The independent technical and wording pass is in `reports/proposal_claim_audit.md`; it does not replace lead approval.
