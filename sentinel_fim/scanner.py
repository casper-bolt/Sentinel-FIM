"""File scanning and hashing logic for Sentinel FIM."""

from __future__ import annotations

import hashlib
from pathlib import Path

from sentinel_fim.models import FileRecord


def hash_file(file_path: Path) -> str:
    """Return the SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def scan_path(root_path: Path) -> list[FileRecord]:
    """Scan a folder and return FileRecords for all files inside it."""

    records: list[FileRecord] = []

    for path in root_path.rglob("*"):
        if path.is_file():
            if path.name == "baseline.json":
                continue
            if "__pycache__" in path.parts:
                continue
            stat = path.stat()

            records.append(
                FileRecord(
                    path=str(path),
                    digest=hash_file(path),
                    size=stat.st_size,
                    modified_at=stat.st_mtime,
                )
            )

    return records