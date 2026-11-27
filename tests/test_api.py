from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_offline_transition_alert_rule():
    payload = {
        "device_id": "RTR-API-101",
        "name": "Branch Router",
        "device_type": "router",
        "ip_address": "192.168.10.1",
        "status": "online",
    }
    assert client.post("/devices", json=payload).status_code == 201
    assert client.patch("/devices/RTR-API-101/status", json={"status": "offline"}).status_code == 200
    assert client.patch("/devices/RTR-API-101/status", json={"status": "offline"}).status_code == 200

    alerts = client.get("/alerts").json()
    matching = [alert for alert in alerts if alert["device_id"] == "RTR-API-101"]
    assert len(matching) == 1
