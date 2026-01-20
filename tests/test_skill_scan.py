from pathlib import Path
from app.skills.scan import scan_skills


def test_scan_skills(tmp_path: Path):
    skill_dir = tmp_path / "skills" / "demo"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("name: demo\n", encoding="utf-8")
    skills = scan_skills([tmp_path / "skills"])
    assert skills[0].name == "demo"
