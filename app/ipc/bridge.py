from PySide6.QtCore import QObject, Slot


class Bridge(QObject):
    @Slot(result=str)
    def ping(self) -> str:
        return "pong"
