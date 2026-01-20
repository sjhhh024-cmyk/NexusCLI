from app.core.paths import workspace_config_dir


def test_workspace_config_dir():
    path = workspace_config_dir(r"C:\\Work")
    assert path == r"C:\\Work\\.nexuscli"
