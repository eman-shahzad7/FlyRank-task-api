import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.postgres_repository import PostgresTaskRepository
from app.routes import build_router
from app.service import NotFoundError, TaskService, ValidationError

load_dotenv()  # reads .env when running locally; harmless inside Docker

app = FastAPI(title="Task API", version="3.0")

# The ONE line that changed: InMemoryTaskRepository() -> PostgresTaskRepository(...)
repo = PostgresTaskRepository(os.environ["DATABASE_URL"])
service = TaskService(repo)
app.include_router(build_router(service))


@app.exception_handler(NotFoundError)
def not_found_handler(request, exc):
    return JSONResponse(status_code=404, content={"error": str(exc)})


@app.exception_handler(ValidationError)
def validation_handler(request, exc):
    return JSONResponse(status_code=400, content={"error": str(exc)})


@app.get("/", summary="Describe the API")
def root():
    return {"name": "Task API", "version": "3.0", "endpoints": ["/tasks"]}


@app.get("/health", summary="Check the server is alive")
def health():
    return {"status": "ok"}