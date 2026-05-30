"""Domain-specific exceptions."""


class DomainError(ValueError):
    """Base exception for domain validation and business rules."""


class TaskNotFoundError(DomainError):
    """Raised when a task cannot be found."""


class TaskValidationError(DomainError):
    """Raised when task data is invalid."""

