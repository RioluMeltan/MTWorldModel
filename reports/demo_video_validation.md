# R-11 demo video validation

## 31 December 2026 initial replacement

The original Forge recording could not be transferred from its machine. On 31 December
2026 UTC, a replacement was captured from the committed live learner app using
`demo/record_demo_node.cjs` and `demo/captions.srt`. It follows the same ~140-second
scripted sequence at seed 0. The local MP4 is gitignored and placed in the private
handoff ZIP under `demo/blackbox-lab-demo.mp4`.

| Check | Result |
| --- | --- |
| Container/codec | MP4 / H.264 |
| Dimensions/pixel format | 1920x1080 / yuv420p |
| Duration/output rate | 140.00 s / 30 fps (four unique screenshot frames per second) |
| Audio | no audio stream; captions are visible in the video |
| File bytes | 1,214,826 |
| SHA-256 | `979ad8008963e3ce8e6546b46f1d02eb3e77b5a3d42565d0614cee2a72fce109` |

`ffmpeg` decoded the full MP4 without errors. Extracted frames at 18, 50, 85, 110
and 130 seconds were visually checked: recommendation, observation, ambiguity,
structural limit, and R-09 result card are readable, with matching captions.
The MP4 extracted from the private handoff ZIP also decoded end to end without
errors and had the same SHA-256 as the local file.

That first capture used four unique frames per second, so pointer motion was less
fluid than Forge's original continuous recording. The lead approved the first
replacement in chat on 31 December 2026.

## 2 January 2027 recapture

The live UI gained scored recommended and next-option probes plus uncertainty
before/after each launch. The proposal and closing card now use the separate
150-case noisy selector stress check. `demo/record_demo.py` replayed both live
lesson modes and produced a new continuous Playwright capture in
`demo-out/blackbox-lab-demo.mp4`. The previous video was replaced locally.

| Check | New result |
| --- | --- |
| Container/codec | MP4 / H.264 |
| Dimensions/pixel format | 1920x1080 / yuv420p |
| Duration/output rate | 144.33 s / 30 fps |
| Audio | no audio stream; captions are burned in |
| File bytes | 3,731,520 |
| SHA-256 | `843b5bfc707204320fc9750a1f40e052e5ef8cb20f755d36acb2e68245814b6f` |

The full MP4 decoded without errors. Frames at 18, 50, 85, 110 and 130 seconds
were visually checked for scored advice, forecast and outcome, ambiguity, reveal,
and the final 150-case card with matching captions. The updated recording still
needs lead playback approval; the prior approval applied to the earlier MP4.
## 2 January four-board recapture

`demo/record_demo.py` now records the fixed four-board seed-0 path with two agent choices, two saved forecasts, two readings and a two-step review before the ambiguity path and stress-check card. The old local MP4 was replaced again; earlier playback approval does not apply to this new file.

| Check | Result |
| --- | --- |
| Container/codec | MP4 / H.264 |
| Dimensions/pixel format/output rate | 1920x1080 / yuv420p / 30 fps |
| Duration | 180.20 s (3:00) |
| Audio | no audio stream; captions burned in |
| File bytes | 4,492,162 |
| SHA-256 | `e77797c9734d118ba6df949b0dfb8c25ed784c5023fbaea342fe3df1466cfa61a` |

Full FFmpeg decode passed. Frames at 18, 50, 65, 90, 115, 140 and 160 seconds were extracted; the sampled first reading, two-step review, ambiguity result and final card were visually checked. The latest file is `demo-out/blackbox-lab-demo.mp4` and is included in the private handoff ZIP after packaging. Lead playback approval remains open.
