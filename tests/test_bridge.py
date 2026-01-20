from app.ipc.bridge import Bridge


def test_bridge_ping():
    bridge = Bridge()
    assert bridge.ping() == "pong"
