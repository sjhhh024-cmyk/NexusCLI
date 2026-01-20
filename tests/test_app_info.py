from app.core.app_info import APP_NAME, APP_VERSION


def test_app_info_constants():
    assert APP_NAME == "NexusCLI"
    assert APP_VERSION == "0.1.0"
