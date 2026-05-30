"""Flask application factory.

This is the composition root: infrastructure wires the domain and application
layers together here, without leaking framework details into the core logic.
"""

from __future__ import annotations

from flask import Flask, jsonify
from flask_cors import CORS

from backend.config import load_settings
from backend.infrastructure.api.task_controller import (
    create_task_blueprint,
    register_error_handlers,
)
from backend.infrastructure.persistence.sqlite_connection import initialize_database
from backend.infrastructure.persistence.sqlite_task_repository import SqliteTaskRepository


def create_app() -> Flask:
    settings = load_settings()

    app = Flask(__name__)
    app.config["SECRET_KEY"] = settings.secret_key
    app.config["DEBUG"] = settings.debug
    app.config["JSON_SORT_KEYS"] = False
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    initialize_database(settings.database_path)

    repository = SqliteTaskRepository(settings.database_path)
    app.register_blueprint(create_task_blueprint(repository))
    register_error_handlers(app)

    @app.get("/api/health")
    def health_check():
        return jsonify({"status": "ok", "message": "Todo API running"})

    return app
