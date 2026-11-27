from copy import deepcopy

from app.models import AlertResponse, DeviceCreate, DeviceResponse


class InMemoryDeviceRepository:
    def __init__(self) -> None:
        self._devices: dict[str, dict] = {}
        self._alerts: list[dict] = []

    def add_device(self, device: DeviceCreate) -> DeviceResponse:
        if device.device_id in self._devices:
            return None
        data = device.model_dump()
        self._devices[device.device_id] = data
        return DeviceResponse(**deepcopy(data))

    def list_devices(self) -> list[DeviceResponse]:
        return [DeviceResponse(**deepcopy(data)) for data in self._devices.values()]

    def get_device(self, device_id: str) -> DeviceResponse | None:
        data = self._devices.get(device_id)
        return DeviceResponse(**deepcopy(data)) if data is not None else None

    def update_status(self, device_id: str, status: str) -> DeviceResponse | None:
        data = self._devices.get(device_id)
        if data is None:
            return None
        data["status"] = status
        return DeviceResponse(**deepcopy(data))

    def save_alert(self, alert: AlertResponse) -> None:
        self._alerts.append(alert.model_dump())

    def list_alerts(self) -> list[AlertResponse]:
        return [AlertResponse(**deepcopy(data)) for data in self._alerts]
