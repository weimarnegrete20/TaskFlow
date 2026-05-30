"""Application use cases.

Each use case performs a single action and delegates persistence to a port.
This keeps the orchestration simple and aligned with SOLID principles.
"""

from __future__ import annotations

from dataclasses import dataclass

from backend.application.ports import TaskRepository
from backend.domain.errors import TaskNotFoundError
from backend.domain.task import Task


@dataclass(slots=True)
class CreateTaskUseCase:
    repository: TaskRepository

    def execute(self, title: str, description: str = "") -> Task:
        task = Task.create(title=title, description=description)
        return self.repository.create(task)


@dataclass(slots=True)
class ListTasksUseCase:
    repository: TaskRepository

    def execute(self) -> list[Task]:
        return self.repository.list_all()


@dataclass(slots=True)
class UpdateTaskUseCase:
    repository: TaskRepository

    def execute(self, task_id: int, title: str, description: str, completed: bool) -> Task:
        current = self.repository.get_by_id(task_id)
        if current is None:
            raise TaskNotFoundError("La tarea solicitada no existe.")

        updated = current.update(title=title, description=description, completed=completed)
        return self.repository.update(updated)


@dataclass(slots=True)
class DeleteTaskUseCase:
    repository: TaskRepository

    def execute(self, task_id: int) -> None:
        current = self.repository.get_by_id(task_id)
        if current is None:
            raise TaskNotFoundError("La tarea solicitada no existe.")

        self.repository.delete(task_id)

