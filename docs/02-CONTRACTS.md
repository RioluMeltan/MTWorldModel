# 02 — Contracts for concurrent work

These are interface targets, not claims that the application exists yet. The adapter owner finalizes exact Python types in rung R-02 and records changes in `docs/08-DECISIONS.md` before other seats depend on them.

**Session seam now available:** `lab.session.LessonStore` implements `create_lesson`, `state`, `recommend`, `predict`, `advise_limit`, `submit_probe`, and `reveal` as an in-memory Python interface with JSON-ready public responses. `create_ambiguity_lesson` exposes a known structural ambiguity fixture. Session persistence remains later integration work.

**Learner transport:** `lab.web` exposes `POST /api/lessons` (`scenario=four|standard|ambiguity`), `GET /api/lessons/{token}`, `GET /api/lessons/{token}/recommend`, `POST /api/lessons/{token}/predict`, `GET /api/lessons/{token}/limit`, `POST /api/lessons/{token}/probe`, and explicit `POST /api/lessons/{token}/reveal`. Sessions are in memory. Public state includes candidate probabilities but not the chosen hidden layout. The browser page is `lab/ui/index.html`. The fixed `four` scenario supports a two-launch learning path at seed 0.

## Existing engine seam

The existing `bbx` engine supplies a public candidate family, legal `Probe` values, a deterministic predictor, an `Observation`, belief update, expected-information selector, and equivalence-class advisor. Import it with licence and version provenance. Do not change its core algorithms merely to make a demo example succeed.

## New lesson seam

| Operation | Input | Output | Owner |
| --- | --- | --- | --- |
| `create_lesson(seed)` | public seed or generated lesson ID | public task, legal probes, opaque lesson token | E |
| `recommend(token)` | current observation history | probe ID, computed score, grounded reason, alternative score | E |
| `submit_probe(token, probe_id)` | legal probe choice | observation, updated belief summary, remaining count | E |
| `predict(token, probe_id)` | unrun legal probe | forecast and uncertainty shown before run | E |
| `advise_limit(token)` | current belief | resolvable / unresolved and, if justified, added measurement | E |
| `reveal(token)` | explicit end-of-lesson action | true layout, trace, feedback facts | E |
| `render_lesson(view)` | data from the above | learner UI | P |

The page must be usable with a fixture implementation of this contract while E connects the live engine. The agent response includes both the chosen probe and **why its possible observations distinguish current candidates**. If the score does not distinguish it from alternatives, the UI says the recommendation is tied.

## Truth and trace

The session store owns hidden truth. Standard responses may include only public candidates, a summary of belief weights, selected probe, observation, and grounded rationale. `reveal` is the sole endpoint returning the hidden layout. Log each decision as `{probe, predicted_outcomes_summary, observation, belief_before, belief_after, recommendation_score}` with a reproducible lesson seed. No personal learner data is required for the prototype.

## Parallel file ownership after source import

- **E / Khepra:** engine adapter, lesson session API, grounding logic, `tests/test_agent*`, `tests/test_boundary*`, generated technical results.
- **P / Videx:** learner page, static assets, accessibility, fixture view, browser demo checks.
- **I / Rho:** docs, presentation source, submission inventory, integration checklist. I may create neutral fixture/schema files before the source import; thereafter contract changes are agreed first.
- **L:** registration, team details, private application ID, final video recording and submission.

Shared source files from the old project are treated as a versioned baseline. If a change to them is essential, propose it in `docs/08-DECISIONS.md` with exact files and affected tests; one seat owns the resulting commit.
