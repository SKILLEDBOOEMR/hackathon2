# FastAPI Backend

Basic FastAPI project layout.

## Structure

```
app/
  main.py             # creates the FastAPI app, CORS, mounts routers
  core/config.py      # settings loaded from .env
  api/router.py       # collects all route modules
  api/routes/         # one file per feature (health.py, items.py)
  schemas/            # Pydantic request/response models
tests/                # pytest tests
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
copy .env.example .env
```

## Run

```powershell
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger docs: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Test

```powershell
pytest
```

## Adding a feature

1. Add a schema in `app/schemas/<feature>.py`.
2. Add routes in `app/api/routes/<feature>.py`.
3. Register the router in `app/api/router.py`.
