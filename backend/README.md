# Todo Draft App Backend

FastAPI backend for the Todo Draft App. Provides a simple REST API for managing todos with `active`, `draft`, and `completed` statuses using an in-memory store.

## Key Files

- `backend/pyproject.toml` - Python project configuration and dependencies managed by `uv`.
- `backend/app/main.py` - FastAPI application, routes, and CORS configuration.
- `backend/app/store.py` - In-memory data store and accessor functions for todos.
- `backend/Dockerfile` - Multi-stage Dockerfile for running the FastAPI app on Railway.
- `backend/railway.toml` - Railway build and deploy configuration.
- `backend/tests/` - pytest-based tests for store accessors and API endpoints.

## Running Locally

```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`.

## Environment Variables

No environment variables are required for this in-memory demo backend.
