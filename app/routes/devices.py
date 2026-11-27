from fastapi import APIRouter, HTTPException, status

from app.models import AlertResponse, DeviceCreate, DeviceResponse, StatusUpdate
from app.repositories.device_repository import InMemoryDeviceRepository
from app.services.device_service import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
    DeviceService,
)

router = APIRouter()
device_service = DeviceService(InMemoryDeviceRepository())


def configure(service: DeviceService) -> None:
    global device_service
    device_service = service


@router.post("/devices", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED,
             responses={409: {"description": "Device ID already exists"}})
def register_device(device: DeviceCreate) -> DeviceResponse:
    try:
        return device_service.register(device)
    except DeviceAlreadyExistsError as exc:
        raise HTTPException(status_code=409, detail=f"Device {exc.args[0]} already exists")


@router.get("/devices", response_model=list[DeviceResponse])
def list_devices() -> list[DeviceResponse]:
    return device_service.list()


@router.get("/devices/{device_id}", response_model=DeviceResponse,
            responses={404: {"description": "Device not found"}})
def get_device(device_id: str) -> DeviceResponse:
    try:
        return device_service.get(device_id)
    except DeviceNotFoundError:
        raise HTTPException(status_code=404, detail="Device not found")


@router.patch("/devices/{device_id}/status", response_model=DeviceResponse,
             responses={404: {"description": "Device not found"}})
def update_status(device_id: str, update: StatusUpdate) -> DeviceResponse:
    try:
        return device_service.update_status(device_id, update)
    except DeviceNotFoundError:
        raise HTTPException(status_code=404, detail="Device not found")


@router.get("/alerts", response_model=list[AlertResponse])
def list_alerts() -> list[AlertResponse]:
    return device_service.list_alerts()


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}
