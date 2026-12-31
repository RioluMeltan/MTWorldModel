# R-21 UI validation — 31 December 2026

**Scope:** live learner page at 375 px and 1280 px, both the separable and ambiguous lessons, seed 0. The reviewer walked start → agent advice → forecast → probe → reveal → review in each case. This is a functional UI check, not a learner study.

## Finding and fix

The first 375 px visit logged one browser console error: the browser requested an absent favicon and received HTTP 404. `lab/ui/index.html` now declares a blank data-URL favicon. No lesson text, layout, agent logic or API response changed. The eight `slides/assets/` screenshots were refreshed from the current app at 1320 px and the rebuilt PPTX was opened and checked in PowerPoint. Forge's recorded video shows the same screen content, so it does not need a new capture for this fix. A minor copy issue, “1 launches” in the review, remains for a later coordinated UI/video revision.

## Checks after the fix

| Width | Lesson | Enabled keyboard controls reached with visible focus ring | Console/page errors | Horizontal overflow | Hidden layout in ordinary API responses |
| --- | --- | --- | --- | --- | --- |
| 375 px | Separable | 5 at start, 7 after forecast, 2 after reveal | 0 | No | No, 5 responses checked |
| 375 px | Ambiguous | 5 / 7 / 2 | 0 | No | No, 5 responses checked |
| 1280 px | Separable | 5 / 7 / 2 | 0 | No | No, 5 responses checked |
| 1280 px | Ambiguous | 5 / 7 / 2 | 0 | No | No, 5 responses checked |

The focus ring is a visible 2 px solid outline on native select and button controls. Both scenarios showed advice, a saved forecast before the reading, an observation, and a review after explicit reveal. The ambiguity flow retained 1.00 bit after a legal probe and showed the suggested extra measurement outside the current legal actions. The browser's error region was empty in all four flows.

**Regression checks:** `tests/test_lab_session.py` passed (7 tests); `tools/smoke_lab.py` passed; the four browser walkthroughs passed. The smoke check also asserts ordinary responses lack `hidden_world` and `features`, and that the hidden layout appears on reveal.

## Screenshots

The full before/after series is in [`ui-validation-before/`](ui-validation-before/) and the matching `ui-<width>-<scenario>-<state>.png` files beside this report. Representative pairs:

| View | Before | After |
| --- | --- | --- |
| Mobile forecast | [375 px separable forecast](ui-validation-before/ui-375-standard-forecast.png) | [375 px separable forecast](ui-375-standard-forecast.png) |
| Mobile ambiguity review | [375 px ambiguity review](ui-validation-before/ui-375-ambiguity-review.png) | [375 px ambiguity review](ui-375-ambiguity-review.png) |
| Desktop review | [1280 px separable review](ui-validation-before/ui-1280-standard-review.png) | [1280 px separable review](ui-1280-standard-review.png) |

The desktop images were pixel-identical before and after. Mobile differences were limited to the current button focus ring after browser automation, with unchanged content and layout. Fresh `slides/assets/` captures show the current visible UI; slides 3 and 5 were visually checked after the deck rebuild.
