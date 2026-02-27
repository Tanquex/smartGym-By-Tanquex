from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.routine import Routine, Exercise
from app.services.openai_service import generate_routine
from app.services.youtube_service import get_exercise_video

routines_bp = Blueprint("routines", __name__)


@routines_bp.route("/routines")
@login_required
def list_routines():
    user_routines = Routine.query.filter_by(user_id=current_user.id).order_by(Routine.created_at.desc()).all()
    preset_routines = Routine.query.filter_by(is_preset=True).all()
    return render_template("routines/list.html", user_routines=user_routines, preset_routines=preset_routines)


@routines_bp.route("/routines/<int:routine_id>")
@login_required
def detail(routine_id):
    routine = Routine.query.get_or_404(routine_id)
    # Verificar que es del usuario o es preset
    if not routine.is_preset and routine.user_id != current_user.id:
        flash("No tienes acceso a esta rutina.", "error")
        return redirect(url_for("routines.list_routines"))

    # Obtener videos de YouTube para cada ejercicio
    exercises_with_videos = []
    for exercise in routine.exercises:
        video = None
        if exercise.youtube_video_id:
            video = {
                "video_id": exercise.youtube_video_id,
                "embed_url": f"https://www.youtube.com/embed/{exercise.youtube_video_id}?rel=0",
            }
        else:
            video = get_exercise_video(exercise.name)
            if video and not video.get("placeholder"):
                # Cachear el video_id en la base de datos
                exercise.youtube_video_id = video["video_id"]
                db.session.commit()

        exercises_with_videos.append({"exercise": exercise, "video": video})

    return render_template("routines/detail.html", routine=routine, exercises_with_videos=exercises_with_videos)


@routines_bp.route("/routines/generate", methods=["GET", "POST"])
@login_required
def generate():
    if request.method == "POST":
        user_data = {
            "name": current_user.name,
            "level": current_user.level,
            "goal": request.form.get("goal", current_user.goal),
            "days": int(request.form.get("days", 3)),
            "equipment": request.form.get("equipment", "Gym completo"),
            "weight": current_user.weight,
            "age": current_user.age,
        }

        result = generate_routine(user_data)

        if not result.get("success"):
            flash("Error al generar la rutina. Intenta de nuevo.", "error")
            return render_template("routines/generate.html")

        ai_data = result["data"]

        # Guardar las rutinas generadas en la base de datos
        saved_routines = []
        for day_data in ai_data.get("days", []):
            routine = Routine(
                user_id=current_user.id,
                title=f"{day_data.get('muscle_group', 'Entrenamiento')} - {day_data.get('day')}",
                day_of_week=day_data.get("day", "Lunes"),
                muscle_group=day_data.get("muscle_group", "General"),
                description=f"Generada por IA — {ai_data.get('routine_name', '')}",
                ai_generated=True,
            )
            db.session.add(routine)
            db.session.flush()

            for i, ex_data in enumerate(day_data.get("exercises", [])):
                exercise = Exercise(
                    routine_id=routine.id,
                    name=ex_data.get("name", ""),
                    sets=ex_data.get("sets", 3),
                    reps=str(ex_data.get("reps", 12)),
                    rest_seconds=ex_data.get("rest_seconds", 60),
                    order_index=i,
                )
                db.session.add(exercise)

            saved_routines.append(routine)

        db.session.commit()

        flash(f"✅ Rutina '{ai_data.get('routine_name')}' generada con {len(saved_routines)} días de entrenamiento.", "success")
        return redirect(url_for("routines.list_routines"))

    return render_template("routines/generate.html", user=current_user)


@routines_bp.route("/routines/<int:routine_id>/delete", methods=["POST"])
@login_required
def delete(routine_id):
    routine = Routine.query.get_or_404(routine_id)
    if routine.user_id != current_user.id:
        flash("No tienes permiso para eliminar esta rutina.", "error")
        return redirect(url_for("routines.list_routines"))
    db.session.delete(routine)
    db.session.commit()
    flash("Rutina eliminada.", "info")
    return redirect(url_for("routines.list_routines"))
