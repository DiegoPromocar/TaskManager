# CLAUDE.md — TaskManager

Guía rápida de comandos y estilo de código para el desarrollo de TaskManager.

## 🛠️ Comandos de Desarrollo

### Ejecutar la Aplicación
Para arrancar el gestor de tareas interactivo en consola (usando el entorno virtual en Windows):
```bash
.venv\Scripts\python main.py
```

### Ejecutar Tests
Para ejecutar la suite de pruebas unitarias con el módulo nativo `unittest`:
```bash
.venv\Scripts\python -m unittest test_task_manager.py -v
```

Si prefieres usar `pytest` (una vez instalado):
```bash
.venv\Scripts\pytest test_task_manager.py -v
```

---

## 🎨 Guía de Estilo y Reglas del Código

### 🐍 Estilo Python
- **Formato**: Seguir la convención PEP 8 (nombres de variables/funciones en `snake_case`, nombres de clases en `PascalCase`).
- **Encoding**: Detección automática en lectura de archivos externos si es necesario (generalmente Windows/Access `cp1252` o `latin-1`).
- **Tipado**: Añadir anotaciones de tipos siempre que sea posible para documentar parámetros y retornos.
- **Comentarios**: Siempre en **español** para explicar la lógica de negocio no evidente.

### 💾 Persistencia y Datos
- **Almacenamiento**: Las tareas se guardan de forma local en el archivo `tasks.json` en formato JSON legible e indentado.
- **Seguridad**: Nunca hardcodear claves de API u otras credenciales. Usar `.env` cargándolo a través de `dotenv`.

### 🧪 Principios de Pruebas
- Priorizar el testeo de la lógica de negocio en `task_manager.py` usando mocks para operaciones de entrada/salida (E/S) y accesos a archivos.
- Evitar que los tests modifiquen o lean el archivo real `tasks.json` de desarrollo/producción (usar mocks como `mock_open`).
