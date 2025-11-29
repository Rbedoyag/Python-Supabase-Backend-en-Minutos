### Python + Supabase: Backend en Minutos

Repositorio de apoyo para el taller **“Python + Supabase: Backend en Minutos”**.  
Aquí encontrarás el código del backend de ejemplo, la estructura del taller y material teórico sobre Supabase.

---

### 1. Requisitos previos

- Python 3.10 o superior.
- Cuenta en Supabase (`https://supabase.com`).
- Editor de código (VS Code, PyCharm, etc.).
- (Opcional) `virtualenv` o `conda` para aislar el entorno.

---

### 2. Instalación del proyecto

1. **Clonar el repositorio**

   ```bash
   git clone https://github.com/Rbedoyag/Python-Supabase-Backend-en-Minutos.git
   cd Python-Supabase-Backend-en-Minutos
   ```

2. **(Opcional) Crear y activar entorno virtual**

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Instalar dependencias**

   ```bash
   pip install -r requirements.txt
   ```

---

### 3. Configuración de Supabase

1. Entra a `https://supabase.com`, crea una cuenta y un nuevo proyecto.
2. En la sección de **Database**, crea una tabla llamada `tasks` con los campos:
   - `id`: `uuid`, primary key, default `uuid_generate_v4()`.
   - `title`: `text`, not null.
   - `done`: `boolean`, default `false`.
   - `created_at`: `timestamp`, default `now()`.
3. En la sección de **Settings → API**, copia:
   - `Project URL` → `SUPABASE_URL`.
   - `anon public key` → `SUPABASE_KEY` (para desarrollo).
4. Crea un archivo `.env` en la raíz del proyecto (puedes basarte en `.env.example`) con:

   ```env
   SUPABASE_URL="https://TU-PROYECTO.supabase.co"
   SUPABASE_KEY="TU-API-KEY"
   ```

---

### 4. Ejecutar el backend

1. Asegúrate de tener el entorno virtual activado (si lo usas) y las variables en `.env`.
2. Ejecuta:

   ```bash
   uvicorn main:app --reload
   ```

3. Abre en el navegador:
   - Documentación interactiva (Swagger): `http://127.0.0.1:8000/docs`
   - Endpoint raíz: `http://127.0.0.1:8000/`

---

### 5. Endpoints principales

- `GET /`  
  Devuelve información básica del backend.

- `GET /tasks`  
  Lista todas las tareas.

- `POST /tasks`  
  Crea una nueva tarea.  
  **Body (JSON)**:

  ```json
  {
    "title": "Mi primera tarea"
  }
  ```

- `PUT /tasks/{task_id}`  
  Actualiza una tarea existente.  
  **Body (JSON)** (campos opcionales):

  ```json
  {
    "title": "Nuevo título",
    "done": true
  }
  ```

- `DELETE /tasks/{task_id}`  
  Elimina una tarea por `id`.

- `GET /me`  
  Endpoint protegido que devuelve información del usuario autenticado.  
  Requiere header:

  ```text
  Authorization: Bearer <TOKEN_DE_SUPABASE>
  ```

---

### 6. Archivos de apoyo del taller

- `taller_estructura.md`  
  Guion detallado del taller de 1 hora (minuto a minuto).

- `presentacion_supabase.md`  
  Contenido base para una presentación sobre qué es Supabase y por qué elegirla.

- `main.py`  
  Backend de ejemplo con FastAPI + Supabase (CRUD + ejemplo de Auth).

---

### 7. Ideas de ejercicios para los asistentes

- **Ejercicio 1**: Añadir un endpoint que marque una tarea como completada (`done = True`) sin modificar el título.
- **Ejercicio 2**: Añadir un campo `user_id` a la tabla `tasks` y filtrar las tareas por usuario autenticado.
- **Ejercicio 3**: Crear un endpoint que devuelva solo las tareas incompletas.
- **Ejercicio 4**: Añadir manejo más detallado de errores (por ejemplo, cuando la conexión a Supabase falla).

---

### 8. Siguientes pasos sugeridos

- Integrar este backend con una app frontend (React, Vue, Svelte, Flutter, etc.).
- Usar Supabase Storage para subir y gestionar archivos.
- Desplegar el backend en plataformas como Railway, Render, Fly.io, etc.
- Añadir pruebas automatizadas y un sistema de logging estructurado.


