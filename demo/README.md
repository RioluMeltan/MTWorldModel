# BLACK BOX Lab demo recording

`record_demo.py` drives the live learner page with Playwright Chromium at 1920x1080,
follows the R-11 capture sequence in `docs/06-DEMO.md` at ~140 s, and encodes the
result to `demo-out/blackbox-lab-demo.mp4`. Captions come from `demo/captions.srt`
and are burned into a caption strip below the scaled UI. The output has **no audio track**.

`record_demo_node.cjs` is a fallback when Python Playwright is unavailable. It captures
the same sequence at four screenshots per second, places captions in the page, and
encodes a 30 fps H.264 MP4. Set `NODE_PATH` to a directory containing `playwright`,
and set `FFMPEG`, `FFPROBE`, and optionally `CHROME_PATH` to local executable paths.
The current local recording was made with Python Playwright; rebuild the private handoff ZIP after changes.

## Run

Start the app and confirm the HTTP boundary smoke first (from the repository root):

```powershell
uv run uvicorn lab.web:app --host 127.0.0.1 --port 8765
uv run python tools/smoke_lab.py
```

In another terminal, install Playwright into the environment if needed, then record:

```powershell
python -m pip install playwright
python -m playwright install ffmpeg      # recording helper
python -m playwright install chromium    # optional if Chrome is installed
python demo/record_demo.py
```

If `ffmpeg` or `ffprobe` is not on `PATH`, pass `--ffmpeg <path> --ffprobe <path>`
(or set `FFMPEG` / `FFPROBE`). Raw Playwright video and frames stay under the
gitignored `demo-out/` directory.

## Current four-board output (2 January 2027)

`demo-out/blackbox-lab-demo.mp4` now shows the default four-board lesson with two advised launches before the ambiguity mode and the 150-case result card. It is a 180.20-second, 1920x1080 H.264/yuv420p, 30 fps captioned video without audio. SHA-256: `e77797c9734d118ba6df949b0dfb8c25ed784c5023fbaea342fe3df1466cfa61a`. Full decode and seven extracted frames passed; see `reports/demo_video_validation.md`. The lead has not yet approved playback of this version.

## Previous output (superseded)

- File: `demo-out/blackbox-lab-demo.mp4` (not committed; gitignored; included in private handoff ZIP)
- 1920x1080, H.264 video, `yuv420p`, 30 fps, 144.33 s (2:24), 3,731,520 bytes
- No audio stream (`-an`)
- Sequence: two separable boards at seed 0 -> agent recommendation with two
  scored tied options -> forecast before observation (90% interval) -> observation with
  updated candidate bars -> reveal and lesson review -> ambiguity lesson with
  unresolved warning and suggested added launch `probe(entry=1, angle=-45, speed=2)`
  -> forecast, run, reveal and structural-limit review with 0.00 expected bits ->
  stress-check closing card (seed 2027, 150 4/8/16-world cases, 2.504 vs 1.801 vs
  1.521 realized bits; live UI remains two-world and human learning is unmeasured).

Check with:

```powershell
ffprobe -v error -show_entries format=duration,size:stream=codec_name,pix_fmt,width,height,r_frame_rate -of default=noprint_wrappers=1 demo-out/blackbox-lab-demo.mp4
```

Decoded frame checks at 18, 50, 85, 110 and 130 seconds are in `demo-out/check-next/`.
The lead approved the earlier replacement MP4 in chat on 31 December 2026; this
updated recording has not yet received separate lead playback approval.
Forge's original 145.53-second MP4 remains on its machine and was not transferred.
