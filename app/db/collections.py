from datetime import datetime

from pymongo.database import Database

from app.config import ALERTS_COLLECTION, DEVICES_COLLECTION


def ensure_indexes(db: Database) -> None:
    db[DEVICES_COLLECTION].create_index("device_id", unique=True, name="device_id_1")
    db[ALERTS_COLLECTION].create_index("device_id", name="alert_device_id_1")
    db[ALERTS_COLLECTION].create_index("timestamp", name="alert_timestamp_1")


def device_document(device) -> dict:
    data = device.model_dump()
    data["ip_address"] = str(data["ip_address"])
    data.setdefault("location", None)
    return data


def document_to_device(document: dict):
    from app.models import DeviceResponse

    document = dict(document)
    document.pop("_id", None)
    document.setdefault("location", None)
    return DeviceResponse(**document)


def alert_document(alert) -> dict:
    data = alert.model_dump()
    if not isinstance(data["timestamp"], datetime):
        data["timestamp"] = datetime.fromisoformat(str(data["timestamp"]))
    return data


def document_to_alert(document: dict):
    from app.models import AlertResponse

    document = dict(document)
    document.pop("_id", None)
    return AlertResponse(**document)
