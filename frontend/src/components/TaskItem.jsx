import React from 'react';

export default function TaskItem({ task, onToggle, onDelete, onEdit }) {
  return (
    <article className={`task-item ${task.completed ? 'task-item--done' : ''}`}>
      <div className="task-item__header">
        <div>
          <h3>{task.title}</h3>
          <p>{task.description || 'Sin descripción'}</p>
        </div>

        <span className="task-chip">{task.completed ? 'Completada' : 'Pendiente'}</span>
      </div>

      <div className="task-item__meta">
        <small>Creada: {new Date(task.created_at).toLocaleString('es-CO')}</small>
        <small>Actualizada: {new Date(task.updated_at).toLocaleString('es-CO')}</small>
      </div>

      <div className="task-item__actions">
        <button type="button" className="secondary-button" onClick={() => onEdit(task)}>
          Editar
        </button>
        <button type="button" className="secondary-button" onClick={() => onToggle(task)}>
          {task.completed ? 'Marcar pendiente' : 'Marcar completa'}
        </button>
        <button type="button" className="danger-button" onClick={() => onDelete(task.id)}>
          Eliminar
        </button>
      </div>
    </article>
  );
}
