from app.cli.adapters.codex import build_codex_adapter


def test_codex_groups():
    adapter = build_codex_adapter()
    group_ids = [g.id for g in adapter.groups]
    assert group_ids == ["session", "config", "tools", "system"]
