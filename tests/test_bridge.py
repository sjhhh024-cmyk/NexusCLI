from pathlib import Path

from app.ipc.bridge import Bridge
from app.ui.main_window import resolve_ui_path


def test_bridge_ping():
    bridge = Bridge()
    assert bridge.ping() == "pong"


def test_resolve_ui_path(tmp_path: Path):
    path = resolve_ui_path(tmp_path)
    assert path.as_posix().endswith("ui/dist/index.html")
