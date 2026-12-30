# BLACK BOX Lab demo recording

`record_demo.py` drives the live learner page with Playwright Chromium at 1920x1080,
follows the R-11 capture sequence in `docs/06-DEMO.md` at ~140 s, and encodes the
result to `demo-out/blackbox-lab-demo.mp4`. Captions come from `demo/captions.srt`
and are burned into a caption strip below the scaled UI. The output has **no audio track**.

## Run

Start the app and confirm the HTTP boundary smoke first (from the repository root):

```powershell
uv run uvicorn lab.web:app --host 127.0.0.1 --port 8765
uv run python tools/smoke_lab.py
```

In another terminal, install Playwright into the environment if needed, then record:

```powershell
uv pip install playwright==1.65.0
python -m playwright install chromium   # only if no Chromium browser is installed
python demo/record_demo.py
```

If `ffmpeg` or `ffprobe` is not on `PATH`, pass `--ffmpeg <path> --ffprobe <path>`
(or set `FFMPEG` / `FFPROBE`). Raw Playwright video and frames stay under the
gitignored `demo-out/` directory.

## Verified output

- File: `demo-out/blackbox-lab-demo.mp4` (not committed; gitignored)
- 1920x1080, H.264 video, `yuv420p`, 30 fps, 145.53 s (2:25.53), 3,578,718 bytes
- No audio stream (`-an`)
- Sequence: two separable boards at seed 0 -> agent recommendation with 1.00-bit
  tie wording -> forecast before observation (90% interval) -> observation with
  updated candidate bars -> reveal and lesson review -> ambiguity lesson with
  unresolved warning and suggested added launch `probe(entry=1, angle=-45, speed=2)`
  -> forecast, run, reveal and structural-limit review with 0.00 expected bits ->
  R-09 closing card (seed 2027, 12 two-world cases, 1.000 vs 0.667 vs 0.667 bits,
  human learning not measured).

Check with:

```powershell
ffprobe -v error -show_entries format=duration,size:stream=codec_name,pix_fmt,width,height,r_frame_rate -of default=noprint_wrappers=1 demo-out/blackbox-lab-demo.mp4
```

Frame-by-frame playback check samples were extracted to `demo-out/frames/` and
`demo-out/frames/key/` during the R-11 capture.
