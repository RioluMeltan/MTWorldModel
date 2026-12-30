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

    if not (REFERENCE / "LICENSE").is_file():
        raise SystemExit("Reference licence missing")
    entries: list[dict[str, str | int]] = []
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED) as package:
        start = ROOT / "START-HERE-FOR-FRIEND.md"
        package.writestr(start.name, start.read_bytes())
        for prefix, files, base in (
            ("project", project_files, ROOT),
            ("reference/MTTWorldModel", reference_files, REFERENCE),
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
            "note": "Project is the tracked working app snapshot. Reference is tracked prior MIT work. Neither directory includes Git history or private application details.",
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
