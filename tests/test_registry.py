from app.cli.registry import AdapterRegistry
from app.cli.types import CliAdapter


def test_registry_register_and_get():
    registry = AdapterRegistry()
    adapter = CliAdapter(
        key="codex",
        label="Codex",
        command=["codex"],
        groups=[],
    )
    registry.register(adapter)
    assert registry.get("codex").label == "Codex"
