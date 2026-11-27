# NetPulse Submission Evidence

## Running Result

- Application: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- OpenAPI: http://127.0.0.1:8000/openapi.json
- Repository mode: MongoDB with in-memory repository retained for isolated tests
- MongoDB database: `netpulse_db`
- MongoDB server: `127.0.0.1:27017`
- Test result: `8 passed`

## Verification Outputs

- Health: `{"status":"ok"}`
- OpenAPI: 5 path entries containing 6 operations
- POST `RTR-SUB-101`: HTTP 201
- First PATCH to offline: HTTP 200
- Repeated PATCH to offline: HTTP 200
- Duplicate POST: HTTP 409
- Alert count: one alert for each tested offline transition

Live command output is recorded in `evidence/api-results.txt`, and pytest output is in `evidence/pytest-results.txt`.

## Screenshots

- ![Six Swagger endpoints](evidence/01-swagger-six-endpoints.png)
- ![POST registration response](evidence/02-post-rtr101-201.png)
- ![Offline status patch](evidence/03-patch-offline-200.png)
- ![Alerts response](evidence/04-alerts-one-record.png)
- ![OpenAPI JSON](evidence/05-openapi-json.png)
- ![MongoDB collections, indexes, documents, and persistence](evidence/06-mongodb-evidence.png)

## Offline Alert Rule

For `RTR-SUB-101`:

1. Initial POST created the device with status `online`.
2. The first offline PATCH changed `online` to `offline` and created one alert.
3. The repeated offline PATCH returned HTTP 200 but did not create another alert.
4. Reposting the same device ID returned HTTP 409.

## MongoDB Status

MongoDB is running locally and FastAPI is using `MongoDeviceRepository`.

Verified results:

- Ping: `{'ok': 1.0}`
- Collections: `alerts` and `devices`
- Unique index: `device_id_1`, `unique=True`
- `RTR-MONGO-101` persisted with status `offline`
- Exactly one `RTR-MONGO-101` alert persisted
- Device and alert remained available after restarting uvicorn

Run this verification command:

```bash
.venv/bin/python -c "from app.db.mongo import get_db; from app.db.collections import ensure_indexes; db=get_db(); ensure_indexes(db); print(db.list_collection_names(), db.devices.index_information())"
```
