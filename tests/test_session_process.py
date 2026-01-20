import sys
from app.session.process import SessionProcess


def test_echo_session_roundtrip(tmp_path):
    proc = SessionProcess([sys.executable, "tests/fixtures/echo_cli.py"])
    proc.start()
    response = proc.send_line("hello")
    assert response.strip() == "echo: hello"
    proc.close()
