from app.cli.types import CliAdapter


class AdapterRegistry:
    def __init__(self) -> None:
        self._items: dict[str, CliAdapter] = {}

    def register(self, adapter: CliAdapter) -> None:
        self._items[adapter.key] = adapter

    def get(self, key: str) -> CliAdapter:
        return self._items[key]

    def list(self) -> list[CliAdapter]:
        return list(self._items.values())
