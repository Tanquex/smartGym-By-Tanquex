import os
import requests
from flask import current_app


def get_weather_recommendation(city: str) -> dict:
    """
    Obtiene el clima actual de la ciudad y recomienda si el cardio
    debe ser al aire libre o en interiores.
    """
    api_key = current_app.config.get("OPENWEATHER_API_KEY", "")

    if not api_key or api_key.startswith("PLACEHOLDER"):
        return {
            "city": city,
            "temp": 22,
            "feels_like": 21,
            "description": "despejado (modo demo)",
            "icon": "01d",
            "humidity": 50,
            "outdoor_recommended": True,
            "message": "☀️ Clima ideal para cardio al aire libre",
            "placeholder": True,
        }

    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric",
            "lang": "es",
        }
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"]
        icon = data["weather"][0]["icon"]
        humidity = data["main"]["humidity"]

        # Condiciones para recomendar cardio exterior
        rain_words = ["lluvia", "llovizna", "tormenta", "nieve", "granizo"]
        is_raining = any(w in description.lower() for w in rain_words)
        outdoor_ok = (10 <= temp <= 33) and not is_raining

        if outdoor_ok:
            message = "☀️ Clima ideal para cardio al aire libre"
        elif is_raining:
            message = "🌧️ Lluvia detectada — mejor entrenar en interiores hoy"
        elif temp < 10:
            message = "🥶 Temperatura muy baja — se recomienda cardio en interiores"
        else:
            message = "🌡️ Temperatura alta — hidratación extra si entrenas afuera"

        return {
            "city": city,
            "temp": round(temp, 1),
            "feels_like": round(feels_like, 1),
            "description": description.capitalize(),
            "icon": icon,
            "humidity": humidity,
            "outdoor_recommended": outdoor_ok,
            "message": message,
            "placeholder": False,
        }

    except Exception as e:
        current_app.logger.error(f"OpenWeather error para '{city}': {e}")
        return {
            "city": city,
            "temp": "--",
            "description": "No disponible",
            "outdoor_recommended": None,
            "message": "⚠️ No se pudo obtener el clima",
            "placeholder": True,
        }
