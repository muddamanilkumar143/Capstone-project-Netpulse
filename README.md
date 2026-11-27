# NetPulse

FastAPI network device monitoring service with an in-memory repository and optional MongoDB persistence.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

For MongoDB, copy `.env.example` to `.env`, start MongoDB locally, and set `REPOSITORY_BACKEND=mongo`.

## Test

```bash
python -m pytest -q
```

# Capstone-project-Netpulse

[NetPulse on GitHub](https://github.com/muddamanilkumar143/NetPulse)

