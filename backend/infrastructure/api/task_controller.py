"""HTTP controller for task resources."""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from backend.application.use_cases import (
    CreateTaskUseCase,
    DeleteTaskUseCase,
    ListTasksUseCase,
    UpdateTaskUseCase,
)
from backend.domain.errors import TaskNotFoundError, TaskValidationError


def create_task_blueprint(repository) -> Blueprint:
    """Build the controller using dependency injection."""

    blueprint = Blueprint("tasks", __name__, url_prefix="/api/tasks")

    create_task = CreateTaskUseCase(repository)
    list_tasks = ListTasksUseCase(repository)
    update_task = UpdateTaskUseCase(repository)
    delete_task = DeleteTaskUseCase(repository)

    @blueprint.get("")
    def list_all_tasks():
        tasks = list_tasks.execute()
        return jsonify([serialize_task(task) for task in tasks])

    @blueprint.post("")
    def create_new_task():
        payload = request.get_json(silent=True) or {}
        task = create_task.execute(
            title=payload.get("title") or "",
            description=payload.get("description") or "",
        )
        return jsonify(serialize_task(task)), 201

    @blueprint.put("/<int:task_id>")
    def update_existing_task(task_id: int):
        payload = request.get_json(silent=True) or {}
        task = update_task.execute(
            task_id=task_id,
            title=payload.get("title") or "",
            description=payload.get("description") or "",
            completed=bool(payload.get("completed", False)),
        )
        return jsonify(serialize_task(task))

    @blueprint.delete("/<int:task_id>")
    def delete_existing_task(task_id: int):
        delete_task.execute(task_id)
        return "", 204

    return blueprint


def serialize_task(task) -> dict:
    """Convert the domain entity into JSON-ready data."""

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": task.created_at,
        "updated_at": task.updated_at,
    }


def register_error_handlers(app) -> None:
    """Attach consistent JSON error responses."""

    @app.errorhandler(TaskValidationError)
    def handle_validation_error(error):
        return jsonify({"error": str(error)}), 400

    @app.errorhandler(TaskNotFoundError)
    def handle_not_found_error(error):
        return jsonify({"error": str(error)}), 404

    @app.errorhandler(400)
    def handle_bad_request(_error):
        return jsonify({"error": "Solicitud inválida."}), 400

    @app.errorhandler(404)
    def handle_not_found(_error):
        return jsonify({"error": "Recurso no encontrado."}), 404
