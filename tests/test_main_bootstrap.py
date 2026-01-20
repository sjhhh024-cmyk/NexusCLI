from pathlib import Path
import sys

from app import main as app_main


def test_ensure_project_root():
    root = Path(app_main._ensure_project_root())
    assert root.exists()
    assert (root / "app" / "main.py").exists()
    assert str(root) in sys.path
