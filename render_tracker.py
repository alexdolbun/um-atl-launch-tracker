#!/usr/bin/env python3
"""Regenerate TRACKER.md and the README status-count block from data/directories.csv.

Run from the repository root:

    python3 render_tracker.py

Or point at a checkout / working copy:

    python3 render_tracker.py --root /path/to/um-atl-launch-tracker

When --root is omitted, the script looks for data/directories.csv next to
itself, then in the current directory, then under /workspace/directory-tracker.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

STATUS_ORDER = [
    "listed",
    "queued",
    "in review",
    "submitted",
    "account-pending",
    "pending-user",
    "badge-required",
    "paid-only",
    "dead",
    "not started",
    "candidate",
]

STATUS_START = "<!-- STATUS_COUNTS:START -->"
STATUS_END = "<!-- STATUS_COUNTS:END -->"

COLUMNS = [
    ("rank", "Rank"),
    ("name", "Name"),
    ("category", "Category"),
    ("cost", "Cost"),
    ("dofollow", "Dofollow"),
    ("account_needed", "Account"),
    ("fits", "Fits UM / ATL"),
    ("status", "Status"),
    ("submitted_UM", "UM link"),
    ("submitted_ATL", "ATL link"),
    ("notes", "Requirements / notes"),
]


def md_escape(value: str) -> str:
    """Escape pipes and collapse newlines so a cell stays on one table row."""
    text = (value or "").replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("|", "\\|")
    text = " ".join(text.split())
    return text


def md_link(label: str, url: str) -> str:
    label = md_escape(label)
    url = (url or "").strip()
    if not url:
        return label
    # Escape parentheses in URLs so the markdown link stays valid.
    safe_url = url.replace("(", "%28").replace(")", "%29")
    return f"[{label}]({safe_url})"


def cell_link(url: str) -> str:
    url = (url or "").strip()
    if not url:
        return ""
    # Only linkify real URLs; confirmation notes stay as plain text.
    if url.lower().startswith(("http://", "https://")):
        safe_url = url.replace("(", "%28").replace(")", "%29")
        return f"[link]({safe_url})"
    return md_escape(url)


def fits_cell(row: dict) -> str:
    um = (row.get("fits_UM") or "").strip() or "—"
    atl = (row.get("fits_ATL") or "").strip() or "—"
    return f"{md_escape(um)} / {md_escape(atl)}"


def load_rows(csv_path: Path) -> list[dict]:
    with csv_path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def status_counts(rows: list[dict]) -> Counter:
    return Counter((row.get("status") or "not started").strip() or "not started" for row in rows)


def render_status_block(rows: list[dict]) -> str:
    counts = status_counts(rows)
    total = len(rows)
    known = set(STATUS_ORDER)
    lines = [
        f"**{total} directories** in the current ranked list.",
        "",
        "| Status | Count |",
        "| --- | ---: |",
    ]
    for status in STATUS_ORDER:
        if counts.get(status):
            lines.append(f"| {status} | {counts[status]} |")
    for status in sorted(k for k in counts if k not in known):
        lines.append(f"| {md_escape(status)} | {counts[status]} |")
    lines.append(f"| **Total** | **{total}** |")
    return "\n".join(lines)


def render_tracker(rows: list[dict]) -> str:
    counts = status_counts(rows)
    header = " | ".join(label for _, label in COLUMNS)
    divider = " | ".join("---" if key != "rank" else "---:" for key, _ in COLUMNS)
    lines = [
        "# Directory tracker",
        "",
        "Full ranked list of startup launch and backlink directories for",
        "[UnicornsMap $UM Radar](https://unicornsmap.com) and",
        "[ArcticTradeLanes $ATL](https://arctictradelanes.com).",
        "Source of truth for the table is [`data/directories.csv`](data/directories.csv).",
        "Regenerate this file with `python3 render_tracker.py`.",
        "",
        render_status_block(rows),
        "",
        "## Legend",
        "",
        "- **listed** — live public listing.",
        "- **queued** — submitted and waiting in a free review or launch queue.",
        "- **in review** — submitted and under manual review.",
        "- **submitted** — filed successfully; no separate queue or review state.",
        "- **account-pending** — site reviewed; an account must be created before a listing can be filed.",
        "- **pending-user** — blocked on a decision, account preference, captcha, or a required form field.",
        "- **badge-required** — a free listing is available only if a badge or footer link is placed; waiting on approval to do that.",
        "- **paid-only** — no usable free path right now; do not pay without approval.",
        "- **dead** — site or submit path is gone (for example a parked domain).",
        "- **not started** — relevant or still being assessed; no submission yet.",
        "- **candidate** — newly found, not yet in the submission queue.",
        "",
        "Dofollow values are `yes`, `no`, `conditional`, or `unknown`.",
        "Domain Rating and traffic figures in the notes come from Launchscaler (Ahrefs) and AgentLaunch 2026 tables, or are marked unknown.",
        "A confirmation or thanks URL is recorded when that is the only public proof of a filing; it is not a live listing.",
        "",
        "## Ranked directories",
        "",
        f"| {header} |",
        f"| {divider} |",
    ]
    for index, row in enumerate(rows, start=1):
        values = {
            "rank": str(index),
            "name": md_link(row.get("name") or "", row.get("url") or ""),
            "category": md_escape(row.get("category") or ""),
            "cost": md_escape(row.get("cost") or ""),
            "dofollow": md_escape(row.get("dofollow") or ""),
            "account_needed": md_escape(row.get("account_needed") or ""),
            "fits": fits_cell(row),
            "status": md_escape(row.get("status") or ""),
            "submitted_UM": cell_link(row.get("submitted_UM") or ""),
            "submitted_ATL": cell_link(row.get("submitted_ATL") or ""),
            "notes": md_escape(row.get("notes") or ""),
        }
        lines.append("| " + " | ".join(values[key] for key, _ in COLUMNS) + " |")
    lines.append("")
    return "\n".join(lines)


def update_readme(readme_path: Path, rows: list[dict]) -> bool:
    if not readme_path.exists():
        return False
    text = readme_path.read_text(encoding="utf-8")
    if STATUS_START not in text or STATUS_END not in text:
        raise SystemExit(
            f"{readme_path} is missing {STATUS_START} / {STATUS_END} markers"
        )
    before, rest = text.split(STATUS_START, 1)
    _, after = rest.split(STATUS_END, 1)
    block = "\n" + render_status_block(rows) + "\n"
    new_text = before + STATUS_START + block + STATUS_END + after
    if new_text != text:
        readme_path.write_text(new_text, encoding="utf-8")
    return True


def find_root(explicit: Path | None) -> Path:
    candidates: list[Path] = []
    if explicit:
        candidates.append(explicit)
    here = Path(__file__).resolve().parent
    candidates.extend(
        [
            here,
            Path.cwd(),
            Path("/workspace/directory-tracker"),
        ]
    )
    for candidate in candidates:
        csv_path = candidate / "data" / "directories.csv"
        if csv_path.exists():
            return candidate
        csv_path = candidate / "directories.csv"
        if csv_path.exists():
            return candidate
    raise SystemExit("Could not find directories.csv (looked for data/directories.csv or directories.csv)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Repository or working-copy root that contains data/directories.csv",
    )
    args = parser.parse_args(argv)

    root = find_root(args.root)
    csv_path = root / "data" / "directories.csv"
    if not csv_path.exists():
        csv_path = root / "directories.csv"
    if not csv_path.exists():
        raise SystemExit(f"No CSV at {csv_path}")

    rows = load_rows(csv_path)
    if not rows:
        raise SystemExit(f"{csv_path} has no data rows")

    tracker_path = root / "TRACKER.md" if (root / "data").exists() else root / "TRACKER.md"
    # Always write TRACKER.md next to README when possible; prefer repo layout.
    if (root / "data" / "directories.csv").exists() or (root / "README.md").exists():
        tracker_path = root / "TRACKER.md"
    tracker_path.write_text(render_tracker(rows), encoding="utf-8")

    readme_path = root / "README.md"
    updated_readme = False
    if readme_path.exists():
        updated_readme = update_readme(readme_path, rows)

    counts = status_counts(rows)
    print(f"Wrote {tracker_path} ({len(rows)} rows)")
    if updated_readme:
        print(f"Updated status counts in {readme_path}")
    elif readme_path.exists() is False:
        print("No README.md yet; status counts were not written there")
    print("Status counts:")
    for status in STATUS_ORDER:
        if counts.get(status):
            print(f"  {status}: {counts[status]}")
    leftover = sorted(k for k in counts if k not in set(STATUS_ORDER))
    for status in leftover:
        print(f"  {status}: {counts[status]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
