# R-11 replacement video validation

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

This capture uses four unique frames per second, so pointer motion is less fluid
than Forge's original continuous recording. The lead approved this replacement
video in chat on 31 December 2026. R-11 is accepted; use this MP4 for submission
unless the lead changes the choice.
