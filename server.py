"""Servidor MCP sencillo para administrar tareas en un archivo JSON."""

import json
from pathlib import Path
from typing import Literal

from mcp.server import MCPServer


BASE_DIR = Path(__file__).resolve().parent
TASKS_FILE = BASE_DIR / "tasks.json"

mcp = MCPServer(
    "todo-server",
    instructions="Administra una lista local de tareas pendientes.",
)


def load_tasks() -> list[dict]:
    if not TASKS_FILE.exists():
        TASKS_FILE.write_text("[]", encoding="utf-8")
    return json.loads(TASKS_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict]) -> None:
    TASKS_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


@mcp.resource("tasks://pending")
def pending_tasks() -> str:
    """Retorna las tareas que todavía no se han completado."""
    pending = [task for task in load_tasks() if not task["completed"]]
    return json.dumps(pending, ensure_ascii=False, indent=2)


@mcp.tool()
def add_task(
    name: str,
    description: str,
    priority: Literal["alta", "media", "baja"],
) -> dict:
    """Agrega una tarea nueva a la lista."""
    tasks = load_tasks()
    task = {
        "id": max((item["id"] for item in tasks), default=0) + 1,
        "name": name,
        "description": description,
        "priority": priority,
        "completed": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    return {"message": "Tarea agregada", "task": task}


@mcp.tool()
def complete_task(task_id: int) -> dict:
    """Marca como completada una tarea usando su ID."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return {"message": "Tarea completada", "task": task}
    raise ValueError(f"No existe una tarea con el ID {task_id}")


@mcp.prompt()
def daily_summary() -> str:
    """Crea una instrucción para resumir el estado de las tareas."""
    tasks = load_tasks()
    pending = sum(not task["completed"] for task in tasks)
    completed = sum(task["completed"] for task in tasks)
    return (
        "Genera un resumen diario corto con estos datos: "
        f"{pending} tarea(s) pendiente(s) y {completed} completada(s). "
        f"Tareas: {json.dumps(tasks, ensure_ascii=False)}"
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
