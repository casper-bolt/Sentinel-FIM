"""Storage utilities for Sentinel FIM.

This module is responsible for saving and loading the baseline data.
The baseline is stored as JSON so it can be reused in future scans.
"""

from __future__ import annotations

import json
from pathlib import Path

from sentinel_fim.models import FileRecord

def save_baseline(
    baseline_path: Path,
    records: list[FileRecord],
) -> None:
    """Save a collection of FileRecords as JSON."""

    data = [record.to_dict() for record in records]

    with baseline_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def load_baseline(
    baseline_path: Path,
) -> list[FileRecord]:
    """Load FileRecords from a JSON baseline."""

    if not baseline_path.exists():
        return []

    with baseline_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return [
        FileRecord.from_dict(record)
        for record in data
    ]