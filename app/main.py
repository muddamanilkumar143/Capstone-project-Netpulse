from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import REPOSITORY_BACKEND
from app.db.collections import ensure_indexes
from app.db.mongo import close_client, get_db
from app.repositories.device_repository import InMemoryDeviceRepository
from app.repositories.mongo_device_repository import MongoDeviceRepository
from app.routes import devices
from app.services.device_service import DeviceService


@asynccontextmanager
async def lifespan(app: FastAPI):
    if REPOSITORY_BACKEND == "mongo":
        db = get_db()
        ensure_indexes(db)
        repository = MongoDeviceRepository(db)
    else:
        repository = InMemoryDeviceRepository()

    devices.configure(DeviceService(repository))
    yield
    close_client()


app = FastAPI(
    title="NetPulse",
    description="Network device monitoring API",
    lifespan=lifespan,
)
app.include_router(devices.router)
