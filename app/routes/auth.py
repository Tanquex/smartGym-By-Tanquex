from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models.user import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))
    return render_template("index.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        level = request.form.get("level", "principiante")
        goal = request.form.get("goal", "tonificar")
        city = request.form.get("city", "Guadalajara").strip()
        weight = request.form.get("weight", None)
        age = request.form.get("age", None)

        if not name or not email or not password:
            flash("Todos los campos obligatorios deben llenarse.", "error")
            return render_template("auth/register.html")

        if User.query.filter_by(email=email).first():
            flash("Ya existe una cuenta con ese correo.", "error")
            return render_template("auth/register.html")

        user = User(
            name=name,
            email=email,
            level=level,
            goal=goal,
            city=city,
            weight=float(weight) if weight else None,
            age=int(age) if age else None,
        )
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        login_user(user)
        flash(f"¡Bienvenido, {user.name}! Tu cuenta fue creada.", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        remember = request.form.get("remember") == "on"

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user, remember=remember)
            next_page = request.args.get("next")
            return redirect(next_page or url_for("dashboard.index"))
        flash("Correo o contraseña incorrectos.", "error")

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada.", "info")
    return redirect(url_for("auth.index"))
