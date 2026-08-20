"""Prueba el servidor en memoria y muestra cinco operaciones MCP."""

import asyncio
import json

from mcp import Client

from server import TASKS_FILE, mcp


def show(label: str, value: object) -> None:
    print(f"\n{label}")
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def tool_text(result: object) -> list[str]:
    return [block.text for block in result.content if hasattr(block, "text")]


async def main() -> None:
    TASKS_FILE.write_text("[]", encoding="utf-8")
    async with Client(mcp, raise_exceptions=True) as client:
        first = await client.call_tool(
            "add_task",
            {"name": "Estudiar MCP", "description": "Leer el capítulo 2", "priority": "alta"},
        )
        show("1. Agregar primera tarea", tool_text(first))

        second = await client.call_tool(
            "add_task",
            {"name": "Hacer diagrama", "description": "Dibujar la arquitectura", "priority": "media"},
        )
        show("2. Agregar segunda tarea", tool_text(second))

        resource = await client.read_resource("tasks://pending")
        show("3. Consultar Resource", [item.text for item in resource.contents])

        completed = await client.call_tool("complete_task", {"task_id": 1})
        show("4. Completar una tarea", tool_text(completed))

        prompt = await client.get_prompt("daily_summary", {})
        show("5. Generar Prompt", [message.content.text for message in prompt.messages])


if __name__ == "__main__":
    asyncio.run(main())
