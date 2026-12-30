"""Show claimable rungs from docs/03-LADDER.md without changing the queue."""

from __future__ import annotations

import re
from pathlib import Path


LADDER = Path(__file__).resolve().parents[1] / "docs" / "03-LADDER.md"
ROW = re.compile(r"^\| (R-\d+) \| (.+?) \| ([LIEP]) \| (.+?) \| .+? \| .+? \| (\[[ ~x!]\]) \|$")
DEP = re.compile(r"R-\d+|S\d+")


def main() -> None:
    body = LADDER.read_text(encoding="utf-8")
    state = re.search(r"\*\*STATE:\*\* `([^`]+)`", body)
    if not state:
        raise SystemExit("Missing STATE line")
    stage_match = re.search(r"STAGE (\d+) OPEN", state.group(1))
    if not stage_match:
        raise SystemExit("STATE needs STAGE N OPEN")
    open_stage = int(stage_match.group(1))

    rows = {}
    section = None
    for line in body.splitlines():
        heading = re.match(r"## Stage (\d+) —", line)
        if heading:
            section = int(heading.group(1))
        match = ROW.match(line)
        if match:
            rung, title, owner, deps, status = match.groups()
            if rung in rows:
                raise SystemExit(f"Duplicate rung {rung}")
            rows[rung] = (section, title, owner, deps, status)

    if not rows:
        raise SystemExit("No ladder rows parsed")
    for rung, (_, _, _, deps, _) in rows.items():
        for dep in DEP.findall(deps):
            if dep.startswith("R-") and dep not in rows:
                raise SystemExit(f"{rung} refers to missing {dep}")

    print(state.group(1))
    for rung, (section, title, owner, deps, status) in rows.items():
        # Registration remains actionable for the lead even when engineering advances.
        if (section != open_stage and rung != "R-00") or status != "[ ]":
            continue
        unmet = [dep for dep in DEP.findall(deps) if dep.startswith("R-") and rows[dep][4] != "[x]"]
        if unmet:
            print(f"BLOCKED {rung} ({owner}): {', '.join(unmet)}")
        else:
            print(f"READY   {rung} ({owner}): {title}")


if __name__ == "__main__":
    main()
