# Sistema de gestion de tareas con Arquitectura Hexagonal

Aplicacion web completa tipo To-Do construida con:

- Backend: Flask + SQLite
- Frontend: React + Vite
- Arquitectura Hexagonal: `domain`, `application`, `infrastructure`
- Estilo de codigo orientado a Clean Code y SOLID

## Estructura del proyecto

```text
backend/
  app.py
  run.py
  config.py
  domain/
  application/
  infrastructure/
  requirements.txt
frontend/
  index.html
  package.json
  vite.config.js
  src/
```

## Arquitectura

### 1. `domain`
Contiene la entidad `Task` y las reglas de negocio:

- validacion del titulo
- normalizacion de datos
- manejo de timestamps

### 2. `application`
Contiene los casos de uso:

- crear tarea
- listar tareas
- actualizar tarea
- eliminar tarea

Esta capa depende de un puerto abstracto `TaskRepository`, no de SQLite ni Flask.

### 3. `infrastructure`
Contiene las implementaciones técnicas:

- Flask como capa HTTP
- SQLite como persistencia
- rutas y controladores REST

## Endpoints REST

- `GET /api/health`
- `GET /api/tasks`
- `POST /api/tasks`
- `PUT /api/tasks/<id>`
- `DELETE /api/tasks/<id>`

Ejemplo de payload para crear tarea:

```json
{
  "title": "Estudiar arquitectura hexagonal",
  "description": "Preparar ejemplos para la exposicion"
}
```

## Requisitos previos

- Python 3.10 o superior
- Node.js 18 o superior

## Ejecucion del backend

1. Entrar a la carpeta del backend:

```bash
cd backend
```

2. Crear entorno virtual:

```bash
python -m venv .venv
```

3. Activar el entorno:

```bash
.venv\Scripts\activate
```

4. Instalar dependencias:

```bash
pip install -r requirements.txt
```

5. Ejecutar el servidor:

```bash
python run.py
```

El backend quedará disponible en:

```text
http://localhost:5000
```

## Ejecucion del frontend

1. Entrar a la carpeta del frontend:

```bash
cd frontend
```

2. Instalar dependencias:

```bash
npm install
```

3. Ejecutar la aplicacion:

```bash
npm run dev
```

El frontend quedará disponible en:

```text
http://localhost:5173
```

## Flujo de uso

1. Levanta el backend.
2. Levanta el frontend.
3. Crea tareas desde el formulario.
4. Visualiza la lista.
5. Marca tareas como completadas o eliminalas.

## Notas academicas

- La entidad de dominio no conoce Flask ni SQLite.
- Los casos de uso orquestan la logica y dependen de una abstraccion.
- La infraestructura se encarga de detalles técnicos.
- La interfaz React consume la API REST sin acoplarse a la base de datos.

## Observacion

En la raiz del workspace existen algunos archivos de prueba previos. El proyecto solicitado vive en las carpetas `backend/` y `frontend/`.
