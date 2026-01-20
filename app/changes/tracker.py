from pathlib import Path
from typing import Dict, Set


Snapshot = Dict[str, int]


def snapshot_files(root: Path) -> Snapshot:
    data: Snapshot = {}
    for path in root.rglob("*"):
        if path.is_file():
            rel = path.relative_to(root).as_posix()
            data[rel] = path.stat().st_mtime_ns
    return data


def diff_snapshots(before: Snapshot, after: Snapshot) -> dict[str, set[str]]:
    before_keys = set(before)
    after_keys = set(after)
    added = after_keys - before_keys
    removed = before_keys - after_keys
    modified: Set[str] = set()
    for key in before_keys & after_keys:
        if before[key] != after[key]:
            modified.add(key)
    return {"added": added, "removed": removed, "modified": modified}
