from typing import Optional

from app.repository import TaskRepository


class NotFoundError(Exception):
    pass


class ValidationError(Exception):
    pass


class TaskService:
    """Business rules. Knows nothing about HTTP or about which database is used."""

    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def list_tasks(self):
        return self.repo.list_all()

    def get_task(self, task_id: int):
        task = self.repo.get(task_id)
        if task is None:
            raise NotFoundError("Task not found")
        return task

    def create_task(self, title: Optional[str]):
        if title is None or not title.strip():
            raise ValidationError("title is required and cannot be empty")
        return self.repo.create(title.strip())

    def update_task(self, task_id: int, title: Optional[str], done: Optional[bool]):
        self.get_task(task_id)  # raises NotFoundError if missing
        if title is None and done is None:
            raise ValidationError("send at least one of: title, done")
        if title is not None:
            if not title.strip():
                raise ValidationError("title cannot be empty")
            title = title.strip()
        return self.repo.update(task_id, title, done)

    def delete_task(self, task_id: int):
        if not self.repo.delete(task_id):
            raise NotFoundError("Task not found")