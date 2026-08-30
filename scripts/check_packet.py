#!/usr/bin/env python3
"""Validate a filled Research Problem-Solving Loop work packet."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_HEADINGS = [
    "# Problem Contract",
    "## Objective",
    "## Formal Output",
    "## Stop Condition",
    "# Actor and Resource Map",
    "## Actors",
    "## Resource Ownership",
    "## Execution Location",
    "# Evidence Boundary",
    "## Facts",
    "## Inferences",
    "## Unknowns",
    "# Hypothesis Table",
    "## Hypothesis A",
    "## Hypothesis B",
    "# Minimum Honest Result",
    "## Baseline",
    "## Reproduction",
    "# Experiment Ledger",
    "## Experiment 1",
    "# Failure Attribution",
    "## Failure Class",
    "## Evidence and Next Displacement",
    "# Delivery and Provenance",
    "## Native Process",
    "## Validation",
    "## Submission and Readback",
    "# Freeze and Return",
    "## Frozen Candidate",
    "## Remaining Unknowns",
    "## Reusable Grain",
]

UNRESOLVED = re.compile(r"(?:待填写|未填写|\bTODO\b|\bTBD\b)", re.IGNORECASE)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def sections(text: str) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    current: str | None = None
    for raw in text.splitlines():
        match = HEADING.match(raw)
        if match:
            current = f"{match.group(1)} {match.group(2)}"
            result.setdefault(current, [])
        elif current is not None:
            result[current].append(raw)
    return result


def meaningful(lines: list[str]) -> str:
    kept = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        kept.append(stripped)
    return "\n".join(kept)


def validate(path: Path) -> dict[str, object]:
    if not path.is_file():
        return {"ok": False, "path": str(path), "missing_file": True, "errors": ["file does not exist"]}

    text = path.read_text(encoding="utf-8")
    parsed = sections(text)
    missing = [heading for heading in REQUIRED_HEADINGS if heading not in parsed]
    empty = [heading for heading in REQUIRED_HEADINGS if heading in parsed and not meaningful(parsed[heading])]
    unresolved = [
        heading
        for heading in REQUIRED_HEADINGS
        if heading in parsed and UNRESOLVED.search(meaningful(parsed[heading]))
    ]

    errors = []
    if missing:
        errors.append(f"missing headings: {', '.join(missing)}")
    if empty:
        errors.append(f"empty sections: {', '.join(empty)}")
    if unresolved:
        errors.append(f"unresolved markers: {', '.join(unresolved)}")

    return {
        "ok": not errors,
        "path": str(path),
        "required_headings": len(REQUIRED_HEADINGS),
        "missing": missing,
        "empty": empty,
        "unresolved": unresolved,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path, help="filled Markdown work packet")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()

    result = validate(args.packet)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif result["ok"]:
        print(f"PASS: {result['path']} ({result['required_headings']} required headings)")
    else:
        print(f"FAIL: {result['path']}", file=sys.stderr)
        for error in result["errors"]:
            print(f"- {error}", file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
