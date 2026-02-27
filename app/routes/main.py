from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user
from app.models.routine import Routine

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    # Mostramos rutinas preset en la landing
    presets = Routine.query.filter_by(is_preset=True).order_by(Routine.id).all()
    return render_template('main/index.html', presets=presets)
