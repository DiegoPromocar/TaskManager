import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Verificamos si existe la API Key en el entorno
gemini_key = os.getenv("GEMINI_API_KEY")

def create_simple_tasks(description):
    """
    Usa la API de Gemini (con el nuevo SDK google-genai) para descomponer una tarea compleja en subtareas accionables.
    """
    if not gemini_key or gemini_key == "TU_API_KEY":
        return ["Error: La API key de Gemini (GEMINI_API_KEY) no está configurada en el archivo .env."]
    
    try:
        prompt = f"""Desglosa la siguiente tarea compleja en una lista de 3 a 5 subtareas simples y accionables.

Tarea: {description}

Formato de respuesta:
- Subtarea 1
- Subtarea 2
- Subtarea 3
- etc.

Responde solo con la lista de subtareas, una por línea, empezando cada línea con un guión."""

        # Instanciamos el cliente del nuevo SDK de Google
        client = genai.Client()
        
        # Realizamos la llamada con el método y estructura de parámetros de la nueva API
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        content = response.text.strip()

        subtasks = []
        for line in content.split("\n"):
            line = line.strip()
            if line and line.startswith("-"):
                subtask = line[1:].strip()
                if subtask:
                    subtasks.append(subtask)

        return subtasks if subtasks else ["Error: No se han podido generar las subtareas."]

    except Exception as e:
        # Imprimir la traza detallada en desarrollo ayuda a identificar errores de clave o red
        print(f"\n[DEBUG] Error detallado de la API de Gemini: {e}\n")
        return ["Error: No se ha podido realizar la conexión a Gemini."]