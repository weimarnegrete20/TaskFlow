"""SQLite implementation of the task repository port."""

from __future__ import annotations

from backend.domain.task import Task
from backend.infrastructure.persistence.sqlite_connection import create_connection


class SqliteTaskRepository:
    """Concrete repository backed by SQLite."""

    def __init__(self, database_path: str) -> None:
        self.database_path = database_path

    def list_all(self) -> list[Task]:
        with create_connection(self.database_path) as connection:
            cursor = connection.execute(
                """
                SELECT id, title, description, completed, created_at, updated_at
                FROM tasks
                ORDER BY completed ASC, created_at DESC, id DESC
                """
            )
            rows = cursor.fetchall()
            return [self._row_to_task(row) for row in rows]

    def get_by_id(self, task_id: int) -> Task | None:
        with create_connection(self.database_path) as connection:
            cursor = connection.execute(
                """
                SELECT id, title, description, completed, created_at, updated_at
                FROM tasks
                WHERE id = ?
                """,
                (task_id,),
            )
            row = cursor.fetchone()
            return self._row_to_task(row) if row else None

    def create(self, task: Task) -> Task:
        with create_connection(self.database_path) as connection:
            cursor = connection.execute(
                """
                INSERT INTO tasks (title, description, completed, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    task.title,
                    task.description,
                    int(task.completed),
                    task.created_at,
                    task.updated_at,
                ),
            )
            connection.commit()
            return Task(
                id=cursor.lastrowid,
                title=task.title,
                description=task.description,
                completed=task.completed,
                created_at=task.created_at,
                updated_at=task.updated_at,
            )

    def update(self, task: Task) -> Task:
        with create_connection(self.database_path) as connection:
            connection.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?, completed = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    task.title,
                    task.description,
                    int(task.completed),
                    task.updated_at,
                    task.id,
                ),
            )
            connection.commit()
            return task

    def delete(self, task_id: int) -> None:
        with create_connection(self.database_path) as connection:
            connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            connection.commit()

    @staticmethod
    def _row_to_task(row) -> Task:
        return Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            completed=bool(row["completed"]),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )
