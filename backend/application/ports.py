"""Ports used by the application layer.

The hexagonal architecture keeps the application independent from the
database implementation. Infrastructure must adapt to these protocols.
"""

from __future__ import annotations

from typing import Protocol

from backend.domain.task import Task


class TaskRepository(Protocol):
    """Persistence contract for tasks."""

    def list_all(self) -> list[Task]:
        raise NotImplementedError

    def get_by_id(self, task_id: int) -> Task | None:
        raise NotImplementedError

    def create(self, task: Task) -> Task:
        raise NotImplementedError

    def update(self, task: Task) -> Task:
        raise NotImplementedError

    def delete(self, task_id: int) -> None:
        raise NotImplementedError

