from datetime import datetime
from app import db

DAYS_ORDER = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]


class Routine(db.Model):
    __tablename__ = "routines"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    title = db.Column(db.String(150), nullable=False)
    day_of_week = db.Column(db.String(20), nullable=False)
    muscle_group = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    is_preset = db.Column(db.Boolean, default=False)       # Rutinas preestablecidas del sistema
    ai_generated = db.Column(db.Boolean, default=False)    # Generadas por IA
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    exercises = db.relationship(
        "Exercise", backref="routine", lazy=True,
        cascade="all, delete-orphan",
        order_by="Exercise.order_index"
    )

    @property
    def day_index(self):
        try:
            return DAYS_ORDER.index(self.day_of_week)
        except ValueError:
            return 99

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "day_of_week": self.day_of_week,
            "muscle_group": self.muscle_group,
            "description": self.description,
            "is_preset": self.is_preset,
            "ai_generated": self.ai_generated,
            "exercises": [e.to_dict() for e in self.exercises],
        }

    def __repr__(self):
        return f"<Routine {self.title} - {self.day_of_week}>"


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    routine_id = db.Column(db.Integer, db.ForeignKey("routines.id"), nullable=False)
    name = db.Column(db.String(150), nullable=False)
    sets = db.Column(db.Integer, default=3)
    reps = db.Column(db.String(20), default="12")      # puede ser "12" o "30 seg"
    rest_seconds = db.Column(db.Integer, default=60)
    youtube_video_id = db.Column(db.String(20), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    order_index = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "sets": self.sets,
            "reps": self.reps,
            "rest_seconds": self.rest_seconds,
            "youtube_video_id": self.youtube_video_id,
            "notes": self.notes,
        }

    def __repr__(self):
        return f"<Exercise {self.name}>"
