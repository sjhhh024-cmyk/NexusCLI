from __future__ import annotations

from pathlib import Path
import sys


def _ensure_project_root() -> Path:
    root = Path(__file__).resolve().parents[1]
    root_str = str(root)
    if root_str not in sys.path:
        sys.path.insert(0, root_str)
    return root


def main() -> None:
    _ensure_project_root()
    from PySide6.QtWidgets import QApplication
    from app.ui.main_window import MainWindow

    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
