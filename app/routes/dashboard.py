from datetime import datetime
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.routine import Routine
from app.services.weather_service import get_weather_recommendation

dashboard_bp = Blueprint("dashboard", __name__)

DAY_MAP = {
    0: "Lunes", 1: "Martes", 2: "Miércoles",
    3: "Jueves", 4: "Viernes", 5: "Sábado", 6: "Domingo"
}


@dashboard_bp.route("/dashboard")
@login_required
def index():
    today_name = DAY_MAP[datetime.now().weekday()]

    # Rutinas del usuario para hoy
    user_routines_today = Routine.query.filter_by(
        user_id=current_user.id, day_of_week=today_name
    ).all()

    # Rutinas preset para hoy
    preset_routines_today = Routine.query.filter_by(
        is_preset=True, day_of_week=today_name
    ).all()

    today_routines = user_routines_today + preset_routines_today

    # Todas las rutinas del usuario
    user_routines = Routine.query.filter_by(user_id=current_user.id).order_by(Routine.created_at.desc()).limit(6).all()

    # Rutinas preset para la semana
    preset_routines = Routine.query.filter_by(is_preset=True).all()

    # Clima
    weather = get_weather_recommendation(current_user.city or "Guadalajara")

    return render_template(
        "dashboard/index.html",
        today=today_name,
        today_routines=today_routines,
        user_routines=user_routines,
        preset_routines=preset_routines,
        weather=weather,
    )
