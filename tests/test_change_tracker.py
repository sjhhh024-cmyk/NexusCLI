from pathlib import Path
from app.changes.tracker import snapshot_files, diff_snapshots


def test_snapshot_diff(tmp_path: Path):
    a = tmp_path / "a.txt"
    a.write_text("one", encoding="utf-8")
    first = snapshot_files(tmp_path)
    a.write_text("two", encoding="utf-8")
    second = snapshot_files(tmp_path)
    diff = diff_snapshots(first, second)
    assert "a.txt" in diff["modified"]
