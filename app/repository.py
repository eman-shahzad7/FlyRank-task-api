from abc import ABC, abstractmethod
from typing import Optional


class TaskRepository(ABC):
    """The interface: every storage backend must offer these 5 methods."""

    @abstractmethod
    def list_all(self) -> list[dict]: ...

    @abstractmethod
    def get(self, task_id: int) -> Optional[dict]: ...

    @abstractmethod
    def create(self, title: str) -> dict: ...

    @abstractmethod
    def update(
        self, task_id: int, title: Optional[str], done: Optional[bool]
    ) -> Optional[dict]: ...

    @abstractmethod
    def delete(self, task_id: int) -> bool: ...


class InMemoryTaskRepository(TaskRepository):
    def __init__(self):
        self._tasks = [
            {"id": 1, "title": "Learn FastAPI", "done": False},
            {"id": 2, "title": "Build a CRUD API", "done": False},
            {"id": 3, "title": "Push to GitHub", "done": False},
        ]

    def list_all(self):
        return list(self._tasks)

    def get(self, task_id):
        return next((t for t in self._tasks if t["id"] == task_id), None)

    def create(self, title):
        next_id = max((t["id"] for t in self._tasks), default=0) + 1
        task = {"id": next_id, "title": title, "done": False}
        self._tasks.append(task)
        return task

    def update(self, task_id, title, done):
        task = self.get(task_id)
        if task is None:
            return None
        if title is not None:
            task["title"] = title
        if done is not None:
            task["done"] = done
        return task

    def delete(self, task_id):
        task = self.get(task_id)
        if task is None:
            return False
        self._tasks.remove(task)
        return True