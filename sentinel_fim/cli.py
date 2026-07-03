"""Command-line interface for Sentinel FIM."""

from __future__ import annotations

import argparse
from pathlib import Path

from sentinel_fim.diff import compare_records
from sentinel_fim.scanner import scan_path
from sentinel_fim.storage import load_baseline, save_baseline


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser."""

    parser = argparse.ArgumentParser(
        prog="sentinel-fim",
        description="A simple file integrity monitor.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    baseline_parser = subparsers.add_parser(
        "baseline",
        help="Create a new baseline for a folder.",
    )
    baseline_parser.add_argument("path", help="Folder to scan.")
    baseline_parser.add_argument(
        "--output",
        default="baseline.json",
        help="Where to save the baseline file.",
    )

    scan_parser = subparsers.add_parser(
        "scan",
        help="Scan a folder and compare it with a baseline.",
    )
    scan_parser.add_argument("path", help="Folder to scan.")
    scan_parser.add_argument(
        "--baseline",
        default="baseline.json",
        help="Path to the baseline file.",
    )

    return parser


def create_baseline(path: Path, output: Path) -> None:
    """Create and save a baseline."""

    records = scan_path(path)
    save_baseline(output, records)

    print(f"Baseline created: {output}")
    print(f"Files recorded: {len(records)}")


def scan_for_changes(path: Path, baseline_path: Path) -> int:
    """Scan a folder and report changes."""

    baseline_records = load_baseline(baseline_path)
    current_records = scan_path(path)

    result = compare_records(baseline_records, current_records)

    if not result.has_changes:
        print("No changes detected.")
        return 0

    print("Changes detected:")
    print()

    for change in result.added:
        print(f"[ADDED] {change.path}")

    for change in result.modified:
        print(f"[MODIFIED] {change.path}")

    for change in result.deleted:
        print(f"[DELETED] {change.path}")

    return 2


def main() -> None:
    """Program entry point."""

    parser = build_parser()
    args = parser.parse_args()

    if args.command == "baseline":
        create_baseline(Path(args.path), Path(args.output))

    elif args.command == "scan":
        exit_code = scan_for_changes(Path(args.path), Path(args.baseline))
        raise SystemExit(exit_code)


if __name__ == "__main__":
    main()