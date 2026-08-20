# Servidor MCP de tareas

Proyecto sencillo para Programación IV. Expone un recurso, dos herramientas y un prompt mediante MCP.

## Requisitos

- Python 3.11 o superior
- Paquete `mcp` 2.0.0

## Instalación

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecución y prueba

Para una prueba automática con cinco operaciones:

```powershell
python demo.py
```

Para iniciar el servidor por `stdio`:

```powershell
python server.py
```

El servidor ofrece:

- Resource `tasks://pending`: lista las tareas pendientes.
- Tool `add_task`: agrega nombre, descripción y prioridad.
- Tool `complete_task`: completa una tarea por ID.
- Prompt `daily_summary`: prepara un resumen diario.

## Configuración de Claude Desktop

Copie `claude_desktop_config.example.json` y sustituya las dos rutas de ejemplo por las rutas absolutas de Python y `server.py`. Después, cierre y vuelva a abrir Claude Desktop.

## Evidencia sugerida

Tome una captura de cada operación en Claude Desktop o MCP Inspector: consultar el recurso, agregar dos tareas, completar una y abrir el prompt. El archivo `evidencia_demo.txt` contiene una prueba automática equivalente.
