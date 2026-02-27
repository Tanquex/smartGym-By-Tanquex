from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.services.openai_service import chat_with_coach
from app.services.weather_service import get_weather_recommendation

api_bp = Blueprint("api", __name__)


@api_bp.route("/chat", methods=["POST"])
@login_required
def chat():
    data = request.get_json()
    if not data or not data.get("message"):
        return jsonify({"error": "Mensaje requerido"}), 400

    message = data["message"].strip()
    history = data.get("history", [])

    if len(message) > 500:
        return jsonify({"error": "Mensaje demasiado largo"}), 400

    response = chat_with_coach(message, history)
    return jsonify({"response": response})


@api_bp.route("/weather", methods=["GET"])
@login_required
def weather():
    city = request.args.get("city", current_user.city or "Guadalajara")
    data = get_weather_recommendation(city)
    return jsonify(data)
