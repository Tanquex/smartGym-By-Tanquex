import os
import requests
from flask import current_app


def get_exercise_video(exercise_name: str) -> dict | None:
    """
    Busca un video tutorial de YouTube para el ejercicio dado.
    Retorna dict con video_id y embed_url, o None si no hay key o hay error.
    """
    api_key = current_app.config.get("YOUTUBE_API_KEY", "")
    if not api_key or api_key.startswith("PLACEHOLDER"):
        # Modo demo: retornar video de muestra
        return {
            "video_id": "dQw4w9WgXcQ",  # placeholder
            "embed_url": "https://www.youtube.com/embed/dQw4w9WgXcQ",
            "title": f"Tutorial: {exercise_name} (API Key pendiente)",
            "placeholder": True,
        }

    try:
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": f"{exercise_name} tutorial gym ejercicio técnica",
            "type": "video",
            "maxResults": 1,
            "key": api_key,
            "videoDuration": "short",
            "relevanceLanguage": "es",
        }
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("items"):
            item = data["items"][0]
            video_id = item["id"]["videoId"]
            return {
                "video_id": video_id,
                "embed_url": f"https://www.youtube.com/embed/{video_id}?rel=0",
                "title": item["snippet"]["title"],
                "placeholder": False,
            }
    except Exception as e:
        current_app.logger.error(f"YouTube API error para '{exercise_name}': {e}")

    return None
