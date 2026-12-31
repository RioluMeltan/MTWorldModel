"""Build a self-contained teammate handoff ZIP from project and tracked reference files."""

from __future__ import annotations

import hashlib
import json
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT.parent / "HACKATHON" / "MTTWorldModel"
OUTPUT = ROOT / "BLACK-BOX-Lab-handoff-2026-12-30.zip"
SOURCE_COMMIT = "b81eeaefd29c357015a33dfddcf145f897444ace"
GUIDE_DIR = ROOT / "inputs" / "organizer-guides"
GUIDE_NAMES = (
    "智賦香江 - 平臺使用指引手冊 - 個人.pdf",
    "HONG KONG AI Agents Challenge - User Guide_EN_Team.pdf",
    "HONG KONG AI Agents Challenge - User Guide_EN_Individual.pdf",
    "Hong Kong AI Agent Challenge_Contestant Briefing Deck.pdf",
)
DEMO_FILE = ROOT / "demo-out" / "blackbox-lab-demo.mp4"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    actual_commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REFERENCE, text=True
    ).strip()
    if actual_commit != SOURCE_COMMIT:
        raise SystemExit(f"Reference HEAD changed: {actual_commit}; review snapshot first")

    project_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    project_names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).split(b"\0")
    project_files = sorted(ROOT / name.decode("utf-8") for name in project_names if name)
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=REFERENCE).split(b"\0")
    reference_files = [REFERENCE / name.decode("utf-8") for name in tracked if name]
    guide_files = [GUIDE_DIR / name for name in GUIDE_NAMES if (GUIDE_DIR / name).is_file()]
    demo_files = [DEMO_FILE] if DEMO_FILE.is_file() else []

    if not (REFERENCE / "LICENSE").is_file():
        raise SystemExit("Reference licence missing")
    entries: list[dict[str, str | int]] = []
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED) as package:
        start = ROOT / "START-HERE-FOR-FRIEND.md"
        package.writestr(start.name, start.read_bytes())
        for prefix, files, base in (
            ("project", project_files, ROOT),
            ("reference/MTTWorldModel", reference_files, REFERENCE),
            ("organizer-guides", guide_files, GUIDE_DIR),
            ("demo", demo_files, DEMO_FILE.parent),
        ):
            for path in files:
                if not path.is_file():
                    raise SystemExit(f"Missing input: {path}")
                arcname = f"{prefix}/{path.relative_to(base).as_posix()}"
                data = path.read_bytes()
                package.writestr(arcname, data)
                entries.append({"path": arcname, "bytes": len(data), "sha256": digest(data)})
        manifest = {
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "project_commit": project_commit,
            "reference_commit": SOURCE_COMMIT,
            "note": "Project is the tracked working app snapshot. Reference is tracked prior MIT work. Optional organizer guides are user-provided PDFs kept outside the public repo. A local demo MP4 is included only if present. No Git history, private application reference, student documents or confirmation email is included.",
            "files": entries,
        }
        package.writestr("MANIFEST.json", json.dumps(manifest, indent=2) + "\n")

    with zipfile.ZipFile(OUTPUT) as package:
        bad = package.testzip()
        if bad:
            raise SystemExit(f"Corrupt ZIP entry: {bad}")
    print(f"{OUTPUT}\n{len(entries)} files, {OUTPUT.stat().st_size} ZIP bytes\nSHA256 {digest(OUTPUT.read_bytes())}")


if __name__ == "__main__":
    main()
