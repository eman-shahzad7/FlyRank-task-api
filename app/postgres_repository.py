from typing import Optional

import psycopg
from psycopg.rows import dict_row

from app.repository import TaskRepository


class PostgresTaskRepository(TaskRepository):
    def __init__(self, dsn: str):
        self.dsn = dsn

    def _connect(self):
        # "with" commits on success and closes the connection
        return psycopg.connect(self.dsn, row_factory=dict_row)

    def list_all(self):
        with self._connect() as conn:
            return conn.execute(
                "SELECT id, title, done FROM tasks ORDER BY id"
            ).fetchall()

    def get(self, task_id: int) -> Optional[dict]:
        with self._connect() as conn:
            return conn.execute(
                "SELECT id, title, done FROM tasks WHERE id = %s", (task_id,)
            ).fetchone()

    def create(self, title: str) -> dict:
        with self._connect() as conn:
            return conn.execute(
                "INSERT INTO tasks (title) VALUES (%s) RETURNING id, title, done",
                (title,),
            ).fetchone()

    def update(self, task_id, title, done) -> Optional[dict]:
        with self._connect() as conn:
            return conn.execute(
                """
                UPDATE tasks
                SET title = COALESCE(%s, title),
                    done  = COALESCE(%s, done)
                WHERE id = %s
                RETURNING id, title, done
                """,
                (title, done, task_id),
            ).fetchone()

    def delete(self, task_id: int) -> bool:
        with self._connect() as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
            return cursor.rowcount > 0