import React, { useEffect, useState } from 'react';

const EMPTY_FORM = { title: '', description: '' };

export default function TaskForm({ task, onSubmit, onCancel, isSaving }) {
  const [formData, setFormData] = useState(EMPTY_FORM);

  useEffect(() => {
    if (task) {
      setFormData({
        title: task.title,
        description: task.description ?? '',
      });
      return;
    }

    setFormData(EMPTY_FORM);
  }, [task]);

  async function handleSubmit(event) {
    event.preventDefault();

    const cleanedTitle = formData.title.trim();
    const cleanedDescription = formData.description.trim();
    if (!cleanedTitle) {
      return;
    }

    await onSubmit({
      title: cleanedTitle,
      description: cleanedDescription,
      completed: task?.completed ?? false,
    });

    if (!task) {
      setFormData(EMPTY_FORM);
    }
  }

  return (
    <form className="task-form" onSubmit={handleSubmit}>
      <div className="field-group">
        <label htmlFor="title">Título</label>
        <input
          id="title"
          value={formData.title}
          onChange={(event) =>
            setFormData((current) => ({ ...current, title: event.target.value }))
          }
          placeholder="Ej. Preparar exposición"
          maxLength={120}
          disabled={isSaving}
        />
      </div>

      <div className="field-group">
        <label htmlFor="description">Descripción</label>
        <textarea
          id="description"
          value={formData.description}
          onChange={(event) =>
            setFormData((current) => ({ ...current, description: event.target.value }))
          }
          placeholder="Detalles opcionales de la tarea"
          rows={3}
          disabled={isSaving}
        />
      </div>

      <div className="form-actions">
        <button className="primary-button" type="submit" disabled={isSaving || !formData.title.trim()}>
          {isSaving ? 'Guardando...' : task ? 'Actualizar tarea' : 'Crear tarea'}
        </button>

        {task ? (
          <button className="secondary-button" type="button" onClick={onCancel} disabled={isSaving}>
            Cancelar edición
          </button>
        ) : null}
      </div>
    </form>
  );
}
