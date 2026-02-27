import os
import json
from flask import current_app

PLACEHOLDER_ROUTINE = {
    "routine_name": "Rutina Generada por IA (Demo)",
    "days": [
        {
            "day": "Lunes",
            "muscle_group": "Pecho y Tríceps",
            "exercises": [
                {"name": "Press de Banca", "sets": 4, "reps": 10, "rest_seconds": 90},
                {"name": "Press Inclinado con Mancuernas", "sets": 3, "reps": 12, "rest_seconds": 75},
                {"name": "Fondos en Paralelas", "sets": 3, "reps": 12, "rest_seconds": 60},
            ],
        },
        {
            "day": "Miércoles",
            "muscle_group": "Espalda y Bíceps",
            "exercises": [
                {"name": "Dominadas", "sets": 4, "reps": 8, "rest_seconds": 90},
                {"name": "Remo con Barra", "sets": 4, "reps": 10, "rest_seconds": 90},
                {"name": "Curl con Barra", "sets": 3, "reps": 12, "rest_seconds": 60},
            ],
        },
        {
            "day": "Viernes",
            "muscle_group": "Piernas y Cardio",
            "exercises": [
                {"name": "Sentadilla con Barra", "sets": 4, "reps": 10, "rest_seconds": 120},
                {"name": "Prensa de Piernas", "sets": 3, "reps": 12, "rest_seconds": 90},
                {"name": "HIIT en Caminadora", "sets": 1, "reps": "20 min", "rest_seconds": 0},
            ],
        },
    ],
}


def generate_routine(user_data: dict) -> dict:
    """Genera una rutina personalizada usando OpenAI."""
    api_key = current_app.config.get("OPENAI_API_KEY", "")

    if not api_key or api_key.startswith("PLACEHOLDER") or api_key.startswith("sk-PLACEHOLDER"):
        return {"success": True, "data": PLACEHOLDER_ROUTINE, "placeholder": True}

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)

        prompt = f"""Eres un entrenador personal experto. Genera una rutina de ejercicios personalizada.

Datos del usuario:
- Nombre: {user_data.get('name', 'Usuario')}
- Nivel: {user_data.get('level', 'principiante')}
- Objetivo: {user_data.get('goal', 'tonificar')}
- Días disponibles por semana: {user_data.get('days', 3)}
- Equipamiento: {user_data.get('equipment', 'Gym completo')}
- Peso: {user_data.get('weight', 'no especificado')} kg
- Edad: {user_data.get('age', 'no especificada')} años

Responde EXCLUSIVAMENTE con un objeto JSON válido (sin markdown, sin texto extra):
{{
  "routine_name": "Nombre descriptivo de la rutina",
  "days": [
    {{
      "day": "Lunes",
      "muscle_group": "Pecho y Tríceps",
      "exercises": [
        {{"name": "Nombre ejercicio", "sets": 3, "reps": 12, "rest_seconds": 60}}
      ]
    }}
  ]
}}"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.7,
        )
        data = json.loads(response.choices[0].message.content)
        return {"success": True, "data": data, "placeholder": False}

    except Exception as e:
        current_app.logger.error(f"OpenAI generate_routine error: {e}")
        return {"success": False, "error": str(e)}


def chat_with_coach(question: str, history: list) -> str:
    """Chat con el entrenador virtual IA."""
    api_key = current_app.config.get("OPENAI_API_KEY", "")

    if not api_key or api_key.startswith("PLACEHOLDER") or api_key.startswith("sk-PLACEHOLDER"):
        return (
            "¡Hola! Soy tu entrenador virtual 💪 (Modo demo — configura tu OpenAI API Key para activar la IA real). "
            "Puedo ayudarte con técnica de ejercicios, nutrición y planificación de entrenamiento. "
            f"Preguntaste: '{question}' — ¡cuando tengas la key activa, te responderé con IA real!"
        )

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)

        messages = [
            {
                "role": "system",
                "content": (
                    "Eres Coach Alex, un entrenador personal experto y motivador. "
                    "Responde en español de México. Sé conciso (máx. 3 párrafos), "
                    "práctico y motivador. Evita respuestas genéricas. "
                    "Si preguntan sobre técnica, describe la ejecución con claridad. "
                    "Si preguntan sobre nutrición, da consejos específicos y basados en evidencia."
                ),
            }
        ]
        # Agregar historial de conversación
        for msg in history[-10:]:  # últimos 10 mensajes para no exceder tokens
            messages.append(msg)
        messages.append({"role": "user", "content": question})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            max_tokens=500,
            temperature=0.8,
        )
        return response.choices[0].message.content

    except Exception as e:
        current_app.logger.error(f"OpenAI chat error: {e}")
        return "Lo siento, hubo un error al conectar con la IA. Intenta de nuevo en un momento."
