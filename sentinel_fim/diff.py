"""Diff logic for Sentinel FIM.

This module compares an old baseline with a new scan and tells us
which files were added, modified, or deleted.
"""

from __future__ import annotations

from sentinel_fim.models import ChangeType, DiffResult, FileChange, FileRecord


def compare_records(
    baseline_records: list[FileRecord],
    current_records: list[FileRecord],
) -> DiffResult:
    """Compare baseline records against current records."""

    baseline_by_path = {
        record.path: record
        for record in baseline_records
    }

    current_by_path = {
        record.path: record
        for record in current_records
    }

    result = DiffResult()

    for path, current_record in current_by_path.items():
        baseline_record = baseline_by_path.get(path)

        if baseline_record is None:
            result.added.append(
                FileChange(
                    path=path,
                    change_type=ChangeType.ADDED,
                    old_record=None,
                    new_record=current_record,
                )
            )
        elif baseline_record.digest != current_record.digest:
            result.modified.append(
                FileChange(
                    path=path,
                    change_type=ChangeType.MODIFIED,
                    old_record=baseline_record,
                    new_record=current_record,
                )
            )

    for path, baseline_record in baseline_by_path.items():
        if path not in current_by_path:
            result.deleted.append(
                FileChange(
                    path=path,
                    change_type=ChangeType.DELETED,
                    old_record=baseline_record,
                    new_record=None,
                )
            )

    return result