from typing import Optional

from fastapi import APIRouter, Response
from pydantic import BaseModel

from app.service import TaskService


class TaskCreate(BaseModel):
    title: Optional[str] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None


def build_router(service: TaskService) -> APIRouter:
    router = APIRouter(prefix="/tasks", tags=["tasks"])

    @router.get("", summary="List all tasks")
    def list_tasks():
        return service.list_tasks()

    @router.get("/{task_id}", summary="Get one task by id")
    def get_task(task_id: int):
        return service.get_task(task_id)

    @router.post("", status_code=201, summary="Create a new task")
    def create_task(body: TaskCreate):
        return service.create_task(body.title)

    @router.put("/{task_id}", summary="Update a task's title and/or done")
    def update_task(task_id: int, body: TaskUpdate):
        return service.update_task(task_id, body.title, body.done)

    @router.delete("/{task_id}", status_code=204, summary="Delete a task")
    def delete_task(task_id: int):
        service.delete_task(task_id)
        return Response(status_code=204)

    return router