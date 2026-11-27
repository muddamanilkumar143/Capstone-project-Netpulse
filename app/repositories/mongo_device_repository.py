from pymongo.errors import DuplicateKeyError

from app.config import ALERTS_COLLECTION, DEVICES_COLLECTION
from app.db.collections import (
    alert_document,
    device_document,
    document_to_alert,
    document_to_device,
)
from app.models import AlertResponse, DeviceCreate, DeviceResponse
from app.services.device_service import DeviceAlreadyExistsError


class MongoDeviceRepository:
    def __init__(self, db) -> None:
        self.db = db
        self.devices = db[DEVICES_COLLECTION]
        self.alerts = db[ALERTS_COLLECTION]

    def add_device(self, device: DeviceCreate) -> DeviceResponse:
        try:
            self.devices.insert_one(device_document(device))
        except DuplicateKeyError:
            raise DeviceAlreadyExistsError(device.device_id)
        document = self.devices.find_one({"device_id": device.device_id})
        return document_to_device(document)

    def list_devices(self) -> list[DeviceResponse]:
        return [document_to_device(document) for document in self.devices.find()]

    def get_device(self, device_id: str) -> DeviceResponse | None:
        document = self.devices.find_one({"device_id": device_id})
        return document_to_device(document) if document else None

    def update_status(self, device_id: str, status: str) -> DeviceResponse | None:
        document = self.devices.find_one_and_update(
            {"device_id": device_id},
            {"$set": {"status": status}},
            return_document=True,
        )
        return document_to_device(document) if document else None

    def save_alert(self, alert: AlertResponse) -> None:
        self.alerts.insert_one(alert_document(alert))

    def list_alerts(self) -> list[AlertResponse]:
        return [document_to_alert(document) for document in self.alerts.find().sort("timestamp", 1)]
