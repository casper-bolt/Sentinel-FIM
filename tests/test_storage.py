from pathlib import Path

from sentinel_fim.diff import compare_records
from sentinel_fim.models import FileRecord
from sentinel_fim.storage import load_baseline, save_baseline


def make_record(path: str, digest: str = "abc") -> FileRecord:
    return FileRecord(
        path=path,
        digest=digest,
        size=10,
        modified_at=123.0,
    )


def test_save_and_load_baseline(tmp_path: Path) -> None:
    baseline_path = tmp_path / "baseline.json"

    records = [
        make_record("file1.txt"),
        make_record("file2.txt", digest="xyz"),
    ]

    save_baseline(baseline_path, records)
    loaded = load_baseline(baseline_path)

    assert loaded == records


def test_detect_added_file() -> None:
    result = compare_records(
        baseline_records=[],
        current_records=[make_record("new.txt")],
    )

    assert result.has_changes
    assert result.total_changes == 1
    assert result.added[0].path == "new.txt"


def test_detect_modified_file() -> None:
    result = compare_records(
        baseline_records=[make_record("file.txt", digest="old")],
        current_records=[make_record("file.txt", digest="new")],
    )

    assert result.has_changes
    assert result.total_changes == 1
    assert result.modified[0].path == "file.txt"


def test_detect_deleted_file() -> None:
    result = compare_records(
        baseline_records=[make_record("old.txt")],
        current_records=[],
    )

    assert result.has_changes
    assert result.total_changes == 1
    assert result.deleted[0].path == "old.txt"