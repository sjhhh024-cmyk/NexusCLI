from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class CliCommand:
    id: str
    label_en: str
    label_zh: str
    command: str


@dataclass(frozen=True)
class CliCommandGroup:
    id: str
    label_en: str
    label_zh: str
    commands: List[CliCommand]


@dataclass(frozen=True)
class CliAdapter:
    key: str
    label: str
    command: List[str]
    groups: List[CliCommandGroup]
