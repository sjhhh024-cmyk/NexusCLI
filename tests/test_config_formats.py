from pathlib import Path
from app.config.formats import load_config, save_config


def test_roundtrip_json(tmp_path: Path):
    path = tmp_path / "cfg.json"
    data = {"model": "x"}
    save_config(path, data)
    assert load_config(path) == data
