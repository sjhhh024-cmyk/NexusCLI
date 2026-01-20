import json
from pathlib import Path


def _load_toml(text: str) -> dict:
    try:
        import tomllib
    except ModuleNotFoundError:
        import tomli as tomllib
    return tomllib.loads(text)


def _dump_toml(data: dict) -> str:
    import tomli_w

    return tomli_w.dumps(data)


def load_config(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return json.loads(text)
    if path.suffix in (".yaml", ".yml"):
        import yaml

        return yaml.safe_load(text) or {}
    if path.suffix == ".toml":
        return _load_toml(text)
    raise ValueError("Unsupported config format")


def save_config(path: Path, data: dict) -> None:
    if path.suffix == ".json":
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        return
    if path.suffix in (".yaml", ".yml"):
        import yaml

        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        return
    if path.suffix == ".toml":
        path.write_text(_dump_toml(data), encoding="utf-8")
        return
    raise ValueError("Unsupported config format")
