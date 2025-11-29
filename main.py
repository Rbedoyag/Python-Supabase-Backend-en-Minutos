"""
Aplicación de ejemplo para el taller:
`Python + Supabase: Backend en Minutos`

Este archivo define una API sencilla usando FastAPI que se conecta a Supabase
para realizar operaciones CRUD sobre una tabla `tasks`.

Puntos clave para el taller:
- Mostrar cómo leer variables de entorno con `python-dotenv`.
- Crear el cliente de Supabase.
- Exponer endpoints sencillos documentados automáticamente por FastAPI.
"""

from typing import List, Any

import os

from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from supabase import create_client, Client
from dotenv import load_dotenv


# Carga variables de entorno desde el archivo .env (si existe)
# Esto permite NO hardcodear las claves en el código.
load_dotenv()


def get_supabase_client() -> Client:
    """
    Crea y devuelve un cliente de Supabase usando las variables de entorno.

    Variables esperadas:
    - SUPABASE_URL
    - SUPABASE_KEY (se puede usar la anon key para desarrollo local)
    """
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    if not url or not key:
        raise RuntimeError(
            "Faltan variables de entorno SUPABASE_URL o SUPABASE_KEY. "
            "Crea un archivo .env basado en .env.example y coloca ahí tus valores."
        )

    return create_client(url, key)


supabase: Client = get_supabase_client()

app = FastAPI(
    title="Backend Python + Supabase",
    description="API de ejemplo para el taller 'Python + Supabase: Backend en Minutos'.",
    version="1.0.0",
)


# ==========================
# Modelos de datos (Pydantic)
# ==========================


class TaskCreate(BaseModel):
    """Modelo para crear una nueva tarea (entrada)."""

    title: str


class TaskUpdate(BaseModel):
    """Modelo para actualizar una tarea existente."""

    title: str | None = None
    done: bool | None = None


class Task(BaseModel):
    """
    Representa una tarea completa tal como viene de la base de datos.
    Los campos deben coincidir con la definición de la tabla en Supabase.
    """

    id: str
    title: str
    done: bool


# ==========================
# Dependencias de autenticación (demo)
# ==========================


def get_current_user(authorization: str = Header(...)) -> Any:
    """
    Dependencia simplificada para obtener el usuario autenticado desde un token JWT.

    En un entorno real:
    - El frontend (web o móvil) obtiene el token al iniciar sesión en Supabase.
    - El token se envía en el header: Authorization: Bearer <token>.
    - Aquí lo validamos usando supabase.auth.get_user(token).
    """
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token inválido")

    token = authorization.split(" ", 1)[1]

    try:
        user_response = supabase.auth.get_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Error validando token con Supabase")

    user = getattr(user_response, "user", None)
    if user is None:
        raise HTTPException(status_code=401, detail="No autorizado")

    return user


# ==========================
# Endpoints públicos
# ==========================


@app.get("/", tags=["info"])
def root():
    """
    Endpoint sencillo para verificar que el backend está funcionando.
    """
    return {
        "message": "Bienvenido al Backend Python + Supabase",
        "docs_url": "/docs",
        "openapi_url": "/openapi.json",
    }


@app.get("/tasks", response_model=List[Task], tags=["tasks"])
def list_tasks():
    """
    Devuelve todas las tareas almacenadas en la tabla `tasks`.
    """
    response = supabase.table("tasks").select("*").execute()
    return response.data or []


@app.post("/tasks", response_model=Task, tags=["tasks"])
def create_task(task: TaskCreate):
    """
    Crea una nueva tarea con `done = False` por defecto.
    """
    response = (
        supabase.table("tasks")
        .insert({"title": task.title, "done": False})
        .execute()
    )

    if not response.data:
        raise HTTPException(status_code=500, detail="No se pudo crear la tarea")

    # Supabase devuelve una lista con las filas insertadas; tomamos la primera.
    return response.data[0]


@app.put("/tasks/{task_id}", response_model=Task, tags=["tasks"])
def update_task(task_id: str, task_update: TaskUpdate):
    """
    Actualiza una tarea existente. Permite cambiar `title` y/o `done`.
    """
    update_data = {k: v for k, v in task_update.dict().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No se recibieron campos para actualizar")

    response = (
        supabase.table("tasks")
        .update(update_data)
        .eq("id", task_id)
        .execute()
    )

    if not response.data:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return response.data[0]


@app.delete("/tasks/{task_id}", tags=["tasks"])
def delete_task(task_id: str):
    """
    Elimina una tarea por su `id`.
    """
    response = supabase.table("tasks").delete().eq("id", task_id).execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return {"message": "Tarea eliminada correctamente"}


# ==========================
# Endpoints protegidos (demo)
# ==========================


@app.get("/me", tags=["auth"])
def read_me(user=Depends(get_current_user)):
    """
    Devuelve información básica del usuario autenticado.

    Este endpoint ejemplifica cómo proteger rutas usando un token JWT
    emitido por Supabase Auth.
    """
    return {"user": user}


if __name__ == "__main__":
    # Permite ejecutar el servidor con: python main.py
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


