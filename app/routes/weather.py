from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from app.services.weather_service import get_weather_recommendation

weather_bp = Blueprint('weather', __name__)


@weather_bp.route('/weather')
@login_required
def get_weather():
    city = request.args.get('city', current_user.city or 'Mexico City')
    data = get_weather_recommendation(city)
    return jsonify(data)
