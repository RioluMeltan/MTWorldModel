"""Check local submission artifacts without claiming human approval or email delivery.

Run from the repository root:
    python tools/submission_preflight.py --ffprobe <path-to-ffprobe>

The organizer's 10-page / 10 MB limit applies to the proposal, not the video or
the teammate handoff ZIP. This check deliberately fails while human-team
placeholders remain in the proposal.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / "slides" / "BLACK-BOX-Lab-proposal.pptx"
VIDEO = ROOT / "demo-out" / "blackbox-lab-demo.mp4"
HANDOFF = ROOT / "BLACK-BOX-Lab-handoff-2026-12-30.zip"
MAX_DECK_BYTES = 10_000_000
PLACEHOLDERS = (
    "lead to insert",
    "to be confirmed",
    "proposal draft",
)
PRIVATE_REF = re.compile(rb"\b[A-Z]{2}-[A-Z]{2}-\d{4,}\b")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def slide_texts(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as package:
        names = sorted(
            (name for name in package.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)),
            key=lambda name: int(re.search(r"slide(\d+)\.xml", name).group(1)),
        )
        return [
            " ".join(node.text or "" for node in ET.fromstring(package.read(name)).iter()
                     if node.tag == "{http://schemas.openxmlformats.org/drawingml/2006/main}t")
            for name in names
        ]


def video_info(path: Path, ffprobe: str) -> dict:
    output = subprocess.check_output(
        [ffprobe, "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height",
         "-of", "json", str(path)],
        text=True,
    )
    return json.loads(output)


def tracked_reference_present() -> bool:
    try:
        names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, stderr=subprocess.DEVNULL).split(b"\0")
    except (OSError, subprocess.CalledProcessError):
        return False
    for name in names:
        if not name:
            continue
        path = ROOT / name.decode("utf-8")
        if path.suffix.lower() in {".md", ".txt", ".json", ".py", ".js", ".cjs", ".html"}:
            if PRIVATE_REF.search(path.read_bytes()):
                return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffprobe", default=shutil.which("ffprobe"))
    parser.add_argument("--require-handoff", action="store_true", help="fail if the friend ZIP is absent")
    parser.add_argument("--video", type=Path,
                        default=VIDEO if VIDEO.is_file() else ROOT.parent / "demo" / VIDEO.name,
                        help="MP4 to validate (defaults to local demo-out or extracted handoff demo)")
    args = parser.parse_args()
    failures: list[str] = []
    video = args.video

    if not DECK.is_file():
        failures.append("proposal PPTX is missing")
    else:
        try:
            slides = slide_texts(DECK)
        except (zipfile.BadZipFile, ET.ParseError, ValueError) as exc:
            failures.append(f"proposal PPTX cannot be read: {exc}")
        else:
            print(f"Proposal: {len(slides)} slides, {DECK.stat().st_size:,} bytes")
            if not 1 <= len(slides) <= 10:
                failures.append("proposal exceeds the 10-page limit or has no slides")
            if DECK.stat().st_size > MAX_DECK_BYTES:
                failures.append("proposal exceeds 10 MB")
            for index, body in enumerate(slides, 1):
                for marker in PLACEHOLDERS:
                    if marker in body.casefold():
                        failures.append(f"slide {index} still contains '{marker}'")

    if not video.is_file():
        failures.append("demo MP4 is missing")
    elif not args.ffprobe:
        failures.append("ffprobe path is needed to validate the demo MP4")
    else:
        try:
            info = video_info(video, args.ffprobe)
            streams = info.get("streams", [])
            visual = [stream for stream in streams if stream.get("codec_type") == "video"]
            duration = float(info.get("format", {}).get("duration", 0))
            print(f"Video: {duration:.2f} s, {video.stat().st_size:,} bytes")
            if not visual or duration <= 0:
                failures.append("demo MP4 has no readable video stream")
        except (OSError, subprocess.CalledProcessError, ValueError, json.JSONDecodeError) as exc:
            failures.append(f"demo MP4 probe failed: {exc}")

    if not HANDOFF.is_file():
        if args.require_handoff:
            failures.append("friend handoff ZIP is missing")
        else:
            print("Friend ZIP: not at this repo root; match check skipped")
    else:
        try:
            with zipfile.ZipFile(HANDOFF) as package:
                manifest = json.loads(package.read("MANIFEST.json"))
                if (ROOT / ".git").exists():
                    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
                    if manifest.get("project_commit") != commit:
                        failures.append("friend handoff ZIP was built before the current commit")
                for arcname, source in (
                    ("project/slides/BLACK-BOX-Lab-proposal.pptx", DECK),
                    ("demo/blackbox-lab-demo.mp4", video),
                ):
                    if source.is_file():
                        if hashlib.sha256(package.read(arcname)).hexdigest() != sha256(source):
                            failures.append(f"friend handoff ZIP has an older {source.name}")
                if package.testzip():
                    failures.append("friend handoff ZIP failed integrity check")
            print(f"Friend ZIP: {HANDOFF.stat().st_size:,} bytes")
        except (zipfile.BadZipFile, KeyError, ValueError, json.JSONDecodeError) as exc:
            failures.append(f"friend handoff ZIP cannot be checked: {exc}")

    if tracked_reference_present():
        failures.append("a private-looking participant reference appears in tracked text")

    if failures:
        for failure in failures:
            print(f"NEEDS WORK: {failure}")
    else:
        print("Mechanical checks passed.")
    print("HUMAN CHECK: confirm team eligibility and slide claims, play the video, and verify email delivery.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
