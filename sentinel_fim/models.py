"""Domain models for Sentinel FIM.

This module defines the core data structures ("the vocabulary") that the rest
of the application speaks in: a snapshot of a single file, the kinds of change
we can detect, an individual detected change, and the overall result of a scan.

Keeping these types in one place means every other module (scanner, baseline,
report, cli) shares the exact same definitions, so they can never disagree
about the shape of the data. This module intentionally contains data only —
no file I/O, no hashing, no printing.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class ChangeType(str, Enum):
    """The kind of difference detected between the baseline and a new scan."""

    ADDED = "added"        # exists now, but was not in the baseline
    MODIFIED = "modified"  # exists in both, but the contents changed
    DELETED = "deleted"    # was in the baseline, but is now gone


@dataclass(frozen=True)
class FileRecord:
    """An immutable snapshot of one file's integrity-relevant state.

    We store the cryptographic hash of the file's contents plus a little
    metadata. Comparing two FileRecords for the same path tells us whether
    that file has changed since the baseline was taken.
    """

    path: str
    digest: str          # hex-encoded content hash, e.g. a SHA-256 digest
    size: int            # file size in bytes
    modified_at: float   # last-modified time as a Unix timestamp

    def to_dict(self) -> dict:
        """Convert this record into a plain dict, ready to be saved as JSON."""
        return {
            "path": self.path,
            "digest": self.digest,
            "size": self.size,
            "modified_at": self.modified_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> FileRecord:
        """Rebuild a FileRecord from a dict that was loaded out of JSON."""
        return cls(
            path=data["path"],
            digest=data["digest"],
            size=data["size"],
            modified_at=data["modified_at"],
        )


@dataclass(frozen=True)
class FileChange:
    """A single detected difference for one path.

    `old_record` is the file's state in the baseline (None if the file is new).
    `new_record` is the file's state in the latest scan (None if it was deleted).
    """

    path: str
    change_type: ChangeType
    old_record: FileRecord | None = None
    new_record: FileRecord | None = None


@dataclass
class DiffResult:
    """The full outcome of comparing a fresh scan against the baseline."""

    added: list[FileChange] = field(default_factory=list)
    modified: list[FileChange] = field(default_factory=list)
    deleted: list[FileChange] = field(default_factory=list)

    @property
    def has_changes(self) -> bool:
        """True if the scan detected any drift at all."""
        return bool(self.added or self.modified or self.deleted)

    @property
    def total_changes(self) -> int:
        """The total number of changes detected across all categories."""
        return len(self.added) + len(self.modified) + len(self.deleted)