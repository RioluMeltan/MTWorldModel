"""Record the live BLACK BOX Lab lesson and encode the R-11 demo video.

Usage:
    uv run python demo/record_demo.py
    uv run python demo/record_demo.py --ffmpeg <path> --ffprobe <path>

The server must already be running at http://127.0.0.1:8765/.
Raw Playwright video goes to demo-out/raw/; the final H.264 MP4 is
demo-out/blackbox-lab-demo.mp4. Captions come from demo/captions.srt.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import Error, Page, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CAPTIONS = ROOT / "demo" / "captions.srt"
DEFAULT_URL = "http://127.0.0.1:8765/"
VIEWPORT = {"width": 1920, "height": 1080}
# Output video sits above a 100 px caption strip, preserving 16:9 content.
VIDEO_W, VIDEO_H = 1742, 980
PAD_W, PAD_H = 1920, 1080
PAD_X = (PAD_W - VIDEO_W) // 2

TITLE_CARD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>BLACK BOX Lab — Demo</title>
<style>
:root{font:16px/1.5 system-ui,sans-serif;background:#08151c;color:#e7f4f4;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center}
.card{width:min(1440px,88vw);padding:56px 64px;border:1px solid #36626b;border-radius:28px;background:#102630}
.eyebrow{color:#8bceca;font-size:22px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin:0}
h1{font-size:64px;margin:10px 0 8px;line-height:1.1}p.sub{font-size:26px;color:#b2c9ca;margin:0 0 34px}
h2{font-size:34px;color:#d5f174;margin:0 0 8px}.meta{font-size:25px;color:#e7f4f4;margin:0 0 26px}
table{width:100%;border-collapse:collapse;font-size:30px}td{padding:10px 0;border-bottom:1px solid #36626b}
td:last-child{text-align:right;font-weight:700;color:#d5f174;font-variant-numeric:tabular-nums}
.note{font-size:22px;color:#b2c9ca;margin:26px 0 0}.note strong{color:#e7f4f4}
</style></head><body><main class="card">
<p class="eyebrow">BLACK BOX Lab · live prototype</p>
<h1>Choose the next experiment</h1>
<p class="sub">Adaptive investigation coach · bounded synthetic lesson · recorded at seed 0</p>
<h2>Synthetic selector stress check</h2>
<p class="meta">Fixed seed 2027 · 150 synthetic cases · 4, 8 or 16 candidate worlds</p>
<table><tbody>
<tr><td>Agent chosen probe</td><td>2.504 realized bits</td></tr>
<tr><td>Fixed-first probe</td><td>1.801 realized bits</td></tr>
<tr><td>Seeded random probe</td><td>1.521 realized bits</td></tr>
</tbody></table>
<p class="note"><strong>Limits:</strong> internal engine comparison after one noisy reading; the live lesson has up to four candidates and human learning is not measured.
The added ambiguity angle is a suggested extension outside the current 27 legal launches.</p>
</main></body></html>"""


def find_tool(name: str, explicit: str | None) -> str:
    if explicit:
        return explicit
    env = os.environ.get(name.upper())
    if env:
        return env
    found = shutil.which(name)
    if found:
        return found
    local = os.environ.get("LOCALAPPDATA", "")
    candidates = sorted(Path(local).glob(f"hermes/tools/ffmpeg-*/bin/{name}.exe")) if local else []
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)
    raise SystemExit(f"{name} not found; pass --{name} <path> or set {name.upper()}")


def parse_srt(path: Path) -> list[tuple[float, float, str]]:
    blocks = re.split(r"\n\s*\n", path.read_text(encoding="utf-8").strip())
    entries: list[tuple[float, float, str]] = []
    for block in blocks:
        lines = block.splitlines()
        if len(lines) < 3:
            continue
        match = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        if not match:
            raise ValueError(f"Bad SRT timing line: {lines[1]!r}")
        h1, m1, s1, ms1, h2, m2, s2, ms2 = map(int, match.groups())
        start = h1 * 3600 + m1 * 60 + s1 + ms1 / 1000
        end = h2 * 3600 + m2 * 60 + s2 + ms2 / 1000
        entries.append((start, end, "\\N".join(lines[2:])))
    if not entries:
        raise ValueError(f"No captions parsed from {path}")
    return entries


def ass_time(seconds: float) -> str:
    centis = round(seconds * 100)
    hours, centis = divmod(centis, 360000)
    minutes, centis = divmod(centis, 6000)
    secs, centis = divmod(centis, 100)
    return f"{hours}:{minutes:02d}:{secs:02d}.{centis:02d}"


def write_ass(captions: list[tuple[float, float, str]], path: Path) -> None:
    lines = [
        "[Script Info]",
        "ScriptType: v4.00+",
        "PlayResX: 1920",
        "PlayResY: 1080",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Default,Segoe UI,30,&H00F4F4E7,&H000000FF,&H001C1508,&H00000000,"
        "0,0,0,0,100,100,0,0,1,1,0,2,60,60,10,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for start, end, text in captions:
        lines.append(f"Dialogue: 0,{ass_time(start)},{ass_time(end)},Default,,0,0,0,,{text}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def wait_until(page: Page, target: float, t0: float) -> None:
    remaining = target - (time.monotonic() - t0)
    if remaining > 0:
        page.wait_for_timeout(round(remaining * 1000))


def record(url: str, raw_dir: Path) -> Path:
    if raw_dir.exists():
        shutil.rmtree(raw_dir)
    raw_dir.mkdir(parents=True)
    try:
        urllib.request.urlopen(url, timeout=5).read()
    except Exception as exc:
        raise SystemExit(f"Server not reachable at {url}: {exc}")

    with sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch()
        except Error:
            browser = playwright.chromium.launch(channel="chrome")
        context = browser.new_context(
            viewport=VIEWPORT,
            record_video_dir=str(raw_dir),
            record_video_size=VIEWPORT,
        )
        page = context.new_page()
        t0 = time.monotonic()
        page.goto(url, wait_until="load")

        wait_until(page, 5, t0)
        page.click("#start")
        page.wait_for_selector("#candidates .bar")
        assert "2.00 bits" in page.inner_text("#uncertainty")
        assert "25.0%" in page.inner_text("#candidates")
        assert "Sealed simulated board" in page.inner_text("#board")

        wait_until(page, 15, t0)
        page.click("#ask")
        page.wait_for_selector("#advice:not([hidden])")
        advice = page.inner_text("#advice")
        assert "1.50 bits" in advice and "Agent suggests" in advice

        wait_until(page, 35, t0)
        page.click("#predict")
        page.wait_for_selector("#forecast:not([hidden])")
        forecast = page.inner_text("#forecast")
        assert "90% interval" in forecast and "saved before observing" in forecast

        wait_until(page, 45, t0)
        page.click("#run")
        page.wait_for_selector("#outcome:not([hidden])")
        assert "The forecast was recorded before this launch." in page.inner_text("#outcome")
        assert "1.00 bits" in page.inner_text("#uncertainty")

        wait_until(page, 55, t0)
        page.click("#ask")
        page.wait_for_selector("#advice:not([hidden])")
        assert "1.00 bits" in page.inner_text("#advice")

        wait_until(page, 68, t0)
        page.click("#predict")
        page.wait_for_selector("#forecast:not([hidden])")

        wait_until(page, 78, t0)
        page.click("#run")
        page.wait_for_selector("#outcome:not([hidden])")
        assert "0.00 bits" in page.inner_text("#uncertainty")

        wait_until(page, 88, t0)
        page.click("#reveal")
        page.wait_for_selector("#feedback:not([hidden])")
        assert "Revealed:" in page.inner_text("#board")
        assert "Lesson review" in page.inner_text("#feedback")
        wait_until(page, 93, t0)
        page.evaluate("window.scrollTo({top: document.documentElement.scrollHeight, behavior:'smooth'})")

        wait_until(page, 105, t0)
        page.evaluate("window.scrollTo(0, 0)")
        page.select_option("#scenario", "ambiguity")
        wait_until(page, 107, t0)
        page.click("#start")
        page.wait_for_function(
            "() => document.querySelector('#limit')?.textContent.includes('same noiseless result')"
        )
        limit = page.inner_text("#limit")
        assert "same noiseless result" in limit
        assert "probe(entry=1, angle=-45, speed=2)" in limit
        assert "50.0%" in page.inner_text("#candidates")

        wait_until(page, 113, t0)
        page.click("#ask")
        page.wait_for_selector("#advice:not([hidden])")
        assert "No remaining legal test" in page.inner_text("#advice")

        wait_until(page, 130, t0)
        page.click("#predict")
        page.wait_for_selector("#forecast:not([hidden])")
        assert "90% interval" in page.inner_text("#forecast")

        wait_until(page, 135, t0)
        page.click("#run")
        page.wait_for_selector("#outcome:not([hidden])")
        assert "50.0%" in page.inner_text("#candidates")

        wait_until(page, 141, t0)
        page.click("#reveal")
        page.wait_for_selector("#feedback:not([hidden])")
        assert "same noiseless result" in page.inner_text("#conclusion")
        assert "(0.00 expected bits)" in page.inner_text("#feedback-steps")
        wait_until(page, 144, t0)
        page.evaluate("window.scrollTo({top: document.documentElement.scrollHeight, behavior:'smooth'})")

        wait_until(page, 150, t0)
        page.set_content(TITLE_CARD, wait_until="load")

        wait_until(page, 175, t0)
        video = page.video
        context.close()
        browser.close()
        if video is None:
            raise SystemExit("Playwright did not produce a video")
        raw_path = Path(video.path())
        return raw_path


def encode(
    raw: Path,
    ass: Path,
    output: Path,
    ffmpeg: str,
    ffprobe: str,
) -> dict:
    output.parent.mkdir(parents=True, exist_ok=True)
    filt = (
        f"scale={VIDEO_W}:{VIDEO_H}:flags=lanczos,"
        f"pad={PAD_W}:{PAD_H}:{PAD_X}:0:color=0x08151c,"
        f"ass={ass.relative_to(ROOT).as_posix()}"
    )
    cmd = [
        ffmpeg,
        "-y",
        "-hide_banner",
        "-loglevel",
        "warning",
        "-i",
        str(raw),
        "-vf",
        filt,
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        "20",
        "-pix_fmt",
        "yuv420p",
        "-r",
        "30",
        "-movflags",
        "+faststart",
        "-an",
        str(output),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    probe = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration,size,format_name:stream=codec_name,pix_fmt,width,height,r_frame_rate",
            "-of",
            "json",
            str(output),
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(probe.stdout)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL)
    parser.add_argument("--out", default=str(ROOT / "demo-out"))
    parser.add_argument("--ffmpeg")
    parser.add_argument("--ffprobe")
    args = parser.parse_args()

    ffmpeg = find_tool("ffmpeg", args.ffmpeg)
    ffprobe = find_tool("ffprobe", args.ffprobe)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    captions = parse_srt(CAPTIONS)
    ass_path = out_dir / "captions.ass"
    write_ass(captions, ass_path)

    raw = record(args.url, out_dir / "raw")
    print(f"Raw recording: {raw}")
    output = out_dir / "blackbox-lab-demo.mp4"
    info = encode(raw, ass_path, output, ffmpeg, ffprobe)
    print(f"Encoded video: {output}")
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
