"""Application configuration helpers.

The project keeps configuration in a tiny module so the Flask app remains
easy to read during academic presentations.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Runtime settings for the API."""

    database_path: str
    secret_key: str
    debug: bool


def load_settings() -> Settings:
    """Load environment-driven settings with safe defaults."""

    base_dir = os.path.dirname(os.path.abspath(__file__))
    default_db = os.path.join(base_dir, "todo.db")

    return Settings(
        database_path=os.environ.get("TODO_APP_DATABASE", default_db),
        secret_key=os.environ.get("FLASK_SECRET_KEY", "todo-app-secret-key"),
        debug=os.environ.get("FLASK_DEBUG", "true").lower() in {"1", "true", "yes"},
    )

