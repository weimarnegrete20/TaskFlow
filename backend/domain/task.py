"""Task entity and business rules.

The entity is intentionally small and explicit so the rules are easy to explain
in an academic setting. Infrastructure should never contain the validation that
belongs here.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone

from .errors import TaskValidationError


def utc_now_iso() -> str:
    """Return a stable ISO-8601 timestamp in UTC."""

    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True, slots=True)
class Task:
    """Todo task entity."""

    id: int | None
    title: str
    description: str
    completed: bool
    created_at: str
    updated_at: str

    @staticmethod
    def create(title: str, description: str = "") -> "Task":
        """Create a new task after validating its business rules."""

        normalized_title = Task._normalize_title(title)
        timestamp = utc_now_iso()
        return Task(
            id=None,
            title=normalized_title,
            description=description.strip(),
            completed=False,
            created_at=timestamp,
            updated_at=timestamp,
        )

    @staticmethod
    def _normalize_title(title: str) -> str:
        cleaned_title = title.strip()
        if not cleaned_title:
            raise TaskValidationError("El título de la tarea es obligatorio.")
        if len(cleaned_title) < 3:
            raise TaskValidationError("El título debe tener al menos 3 caracteres.")
        if len(cleaned_title) > 120:
            raise TaskValidationError("El título no puede superar 120 caracteres.")
        return cleaned_title

    def update(self, title: str, description: str, completed: bool) -> "Task":
        """Return a new task instance with the provided values."""

        return replace(
            self,
            title=self._normalize_title(title),
            description=description.strip(),
            completed=bool(completed),
            updated_at=utc_now_iso(),
        )

    def mark_completed(self, completed: bool) -> "Task":
        """Toggle completion while keeping the rest of the entity immutable."""

        return replace(self, completed=bool(completed), updated_at=utc_now_iso())
