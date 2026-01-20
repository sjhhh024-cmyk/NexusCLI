from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class SkillInfo:
    name: str
    path: Path


def _read_name(skill_md: Path) -> str:
    for line in skill_md.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("name:"):
            return line.split(":", 1)[1].strip()
    return skill_md.parent.name


def scan_skills(roots: Iterable[Path]) -> list[SkillInfo]:
    results: list[SkillInfo] = []
    for root in roots:
        if not root.exists():
            continue
        for skill_md in root.rglob("SKILL.md"):
            results.append(SkillInfo(_read_name(skill_md), skill_md.parent))
    return results
