# AGENTS.md — Arquitectura de Agentes en TaskManager

Este documento define la estrategia, roles y flujos de trabajo de los agentes de Inteligencia Artificial que colaboran en el desarrollo, mantenimiento y ejecución inteligente de **TaskManager**.

---

## 🤖 Roles de Agentes de Desarrollo

### 1. Agente Principal (Antigravity)
- **Rol**: Arquitecto y desarrollador senior del proyecto.
- **Objetivo**: Escribir código limpio, mantener la consistencia del sistema de archivos, gestionar la persistencia en `tasks.json` y garantizar que el código se pruebe adecuadamente sin romper dependencias.
- **Directrices Clave**:
  - Respetar siempre el archivo `CLAUDE.md`.
  - Explicar conceptos clave y patrones aplicados (rol de profesor).
  - Mantener las respuestas concisas y proponer commits lógicos.

### 2. Agentes del Sistema de Ejecución (En la lógica de la App)
En el código de la aplicación (`ai_service.py`), podemos conceptualizar a la IA que divide tareas como un agente especializado:
- **Rol**: *Decomposer Agent* (Agente Descomponedor).
- **Objetivo**: Tomar una cadena de texto que describe una meta compleja y transformarla en una secuencia ordenada de 3 a 5 subtareas atómicas y ejecutables.
- **Modelo sugerido**: Modelos rápidos y con buena capacidad de razonamiento (estructuración de outputs).

---

## 📈 Flujo Multiagente Propuesto (Evolución del Proyecto)

Para avanzar en el aprendizaje de arquitecturas de agentes, podemos estructurar la descomposición de tareas de una forma más robusta usando un patrón de **Orquestación/Refinamiento (Orchestrator-Workers)**:

```mermaid
graph TD
    User([Usuario]) -->|Meta compleja| Orchestrator[Agente Orquestador]
    Orchestrator -->|1. Descompone| Decomposer[Agente Descomponedor]
    Decomposer -->|Subtareas en bruto| Refiner[Agente Refinador/Validador]
    Refiner -->|2. Corrige y formatea| Orchestrator
    Orchestrator -->|3. Tareas listas| TaskManager[Gestor de Tareas JSON]
```

1. **Agente Orquestador (Orchestrator)**: Recibe la meta principal del usuario, coordina a los subagentes y decide cuándo insertar las tareas finales en `tasks.json`.
2. **Agente Descomponedor (Worker - Decomposer)**: Escribe el desglose de tareas en bruto.
3. **Agente Evaluador/Refinador (Worker - Critic/Refiner)**: Revisa que las tareas propuestas sean realistas, no estén duplicadas y sigan un formato accionable ("Verbo de acción + objeto").

---

## 🛠️ MCPs y Plugins Recomendados para este Entorno

Para enriquecer tu experiencia con Antigravity en este proyecto, te sugerimos utilizar o habilitar los siguientes **MCPs (Model Context Protocol)** si los tienes configurados:

- **Filesystem MCP**: Para permitir a los agentes realizar lecturas y escrituras eficientes y seguras de los archivos `.py` y `tasks.json`.
- **Sequential Thinking MCP**: Útil para tareas de refactorización donde la IA necesita razonar paso a paso antes de proponer cambios estructurales grandes en el código.
