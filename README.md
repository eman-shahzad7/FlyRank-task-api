# Task API (FastAPI + Postgres + Docker)

CRUD to-do API with layered architecture: routes → service → repository.

## Run the whole stack

```bash
cp .env.example .env      # then set your own password
docker compose up --build
```

API: http://localhost:8000 · Swagger UI: http://localhost:8000/docs

## Configuration
The connection string comes from environment variables. `.env` is gitignored; `.env.example` shows the required keys.

## Architecture: what changed and what didn't
I replaced the in-memory repository with `PostgresTaskRepository`, which implements the same `TaskRepository` interface.
- `service.py` and `routes.py`: **unchanged**.
- `repository.py`: unchanged (the new class lives in its own file).
- Changed: the new `postgres_repository.py`, and one line in `main.py`
  where the repository is chosen. (Honest note: that wiring line is the
  one place that had to change.)

## How I proved persistence
1. `docker compose up -d --build`
2. Created a task with POST /tasks
3. `docker compose restart app` → task still there
4. `docker compose down` then `docker compose up -d` → task still there
The data lives in the `pgdata` Docker volume, not in the container.

## Endpoints
| Method | Path | Success | Errors |
|---|---|---|---|
| GET | /tasks | 200 | |
| GET | /tasks/{id} | 200 | 404 |
| POST | /tasks | 201 | 400 |
| PUT | /tasks/{id} | 200 | 400, 404 |
| DELETE | /tasks/{id} | 204 | 404 |

## Reset the database
`docker compose down -v` deletes the volume (all data).