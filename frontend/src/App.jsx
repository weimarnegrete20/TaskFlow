import React, { useEffect, useMemo, useState } from 'react';
import { createTask, deleteTask, listTasks, updateTask } from './api/tasksApi';
import TaskForm from './components/TaskForm';
import TaskList from './components/TaskList';

export default function App() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState('all');
  const [editingTask, setEditingTask] = useState(null);

  useEffect(() => {
    void loadTasks();
  }, []);

  async function loadTasks() {
    setLoading(true);
    setError('');
    setEditingTask(null);
    try {
      const data = await listTasks();
      setTasks(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function handleCreateTask(payload) {
    setSaving(true);
    setError('');
    try {
      if (editingTask) {
        const task = await updateTask(editingTask.id, payload);
        setTasks((current) =>
          current.map((currentTask) => (currentTask.id === task.id ? task : currentTask)),
        );
        setEditingTask(null);
      } else {
        const task = await createTask(payload);
        setTasks((current) => [task, ...current]);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  async function handleDeleteTask(id) {
    setError('');
    try {
      await deleteTask(id);
      setTasks((current) => current.filter((task) => task.id !== id));
      setEditingTask((current) => (current?.id === id ? null : current));
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleToggleTask(task) {
    setError('');
    try {
      const updated = await updateTask(task.id, {
        title: task.title,
        description: task.description,
        completed: !task.completed,
      });
      setTasks((current) =>
        current.map((currentTask) => (currentTask.id === updated.id ? updated : currentTask)),
      );
      if (editingTask?.id === task.id) {
        setEditingTask(updated);
      }
    } catch (err) {
      setError(err.message);
    }
  }

  function handleStartEdit(task) {
    setError('');
    setEditingTask(task);
  }

  function handleCancelEdit() {
    setEditingTask(null);
  }

  const visibleTasks = useMemo(() => {
    if (filter === 'active') {
      return tasks.filter((task) => !task.completed);
    }
    if (filter === 'done') {
      return tasks.filter((task) => task.completed);
    }
    return tasks;
  }, [tasks, filter]);

  const pendingCount = tasks.filter((task) => !task.completed).length;
  const doneCount = tasks.filter((task) => task.completed).length;

  return (
    <main className="app-shell">
      <section className="hero-card">
        <div className="hero-copy">
          <span className="eyebrow">Arquitectura hexagonal</span>
          <h1>TaskFlow ⭐</h1>
          <p>
            La interfaz consume una API REST separada por capas. El dominio contiene las reglas,
            la aplicación coordina los casos de uso y la infraestructura conecta Flask con SQLite.
          </p>
        </div>

        <div className="stats-grid">
          <article>
            <strong>{tasks.length}</strong>
            <span>Total</span>
          </article>
          <article>
            <strong>{pendingCount}</strong>
            <span>Pendientes</span>
          </article>
          <article>
            <strong>{doneCount}</strong>
            <span>Completadas</span>
          </article>
        </div>
      </section>

      <section className="panel">
        <div className="panel__header">
          <div>
            <h2>{editingTask ? 'Editar tarea' : 'Nueva tarea'}</h2>
            <p>
              Captura tareas simples o agrega detalles para una mejor exposición académica.
            </p>
          </div>

          <div className="filters">
            <button
              type="button"
              className={filter === 'all' ? 'filter-button filter-button--active' : 'filter-button'}
              onClick={() => setFilter('all')}
            >
              Todas
            </button>
            <button
              type="button"
              className={filter === 'active' ? 'filter-button filter-button--active' : 'filter-button'}
              onClick={() => setFilter('active')}
            >
              Activas
            </button>
            <button
              type="button"
              className={filter === 'done' ? 'filter-button filter-button--active' : 'filter-button'}
              onClick={() => setFilter('done')}
            >
              Completadas
            </button>
          </div>
        </div>

        <TaskForm
          task={editingTask}
          onSubmit={handleCreateTask}
          onCancel={handleCancelEdit}
          isSaving={saving}
        />

        {editingTask ? (
          <div className="edit-banner">
            Editando: <strong>{editingTask.title}</strong>
          </div>
        ) : null}

        {error ? <div className="error-banner">{error}</div> : null}

        <div className="panel__header panel__header--compact">
          <div>
            <h2>Listado</h2>
            <p>Las tareas se cargan desde la API REST y se sincronizan con SQLite.</p>
          </div>
          <button type="button" className="secondary-button" onClick={loadTasks}>
            Recargar
          </button>
        </div>

        {loading ? (
          <div className="loading-state">Cargando tareas...</div>
        ) : (
          <TaskList
            tasks={visibleTasks}
            onToggle={handleToggleTask}
            onDelete={handleDeleteTask}
            onEdit={handleStartEdit}
          />
        )}
      </section>
    </main>
  );
}
