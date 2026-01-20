from pathlib import Path

from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow

from app.ipc.bridge import Bridge


def resolve_ui_path(base: Path) -> Path:
    return base / "ui" / "dist" / "index.html"


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("NexusCLI")
        self.view = QWebEngineView(self)
        self.setCentralWidget(self.view)
        channel = QWebChannel(self.view.page())
        channel.registerObject("nexuscli", Bridge())
        self.view.page().setWebChannel(channel)
        ui_path = resolve_ui_path(Path("."))
        if ui_path.exists():
            self.view.setUrl(ui_path.resolve().as_uri())
        else:
            self.view.setHtml("<h1>NexusCLI UI not built</h1>")
