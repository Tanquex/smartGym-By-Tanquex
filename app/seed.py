import click
from flask.cli import with_appcontext
from app import db
from app.models.routine import Routine, Exercise

PRESET_ROUTINES = [
    {
        "title": "Pecho y Trícep",
        "day_of_week": "Lunes",
        "muscle_group": "Pecho / Tríceps",
        "description": "Entrenamiento de empuje enfocado en pectoral mayor y tríceps braquial.",
        "exercises": [
            {"name": "Press de Banca con Barra", "sets": 4, "reps": "10", "rest_seconds": 90, "order_index": 0},
            {"name": "Press de Banca Inclinado con Mancuernas", "sets": 3, "reps": "12", "rest_seconds": 75, "order_index": 1},
            {"name": "Aperturas con Mancuernas (Vuelos)", "sets": 3, "reps": "15", "rest_seconds": 60, "order_index": 2},
            {"name": "Fondos en Paralelas (Tríceps)", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 3},
            {"name": "Press Francés con Barra", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 4},
            {"name": "Extensión de Tríceps en Polea", "sets": 3, "reps": "15", "rest_seconds": 45, "order_index": 5},
        ],
    },
    {
        "title": "Espalda y Bícep",
        "day_of_week": "Martes",
        "muscle_group": "Espalda / Bíceps",
        "description": "Entrenamiento de jalón para dorsal ancho, romboides y bíceps braquial.",
        "exercises": [
            {"name": "Dominadas o Jalón al Pecho", "sets": 4, "reps": "8", "rest_seconds": 90, "order_index": 0},
            {"name": "Remo con Barra (Pendlay Row)", "sets": 4, "reps": "10", "rest_seconds": 90, "order_index": 1},
            {"name": "Remo con Mancuerna a Una Mano", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 2},
            {"name": "Curl con Barra", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 3},
            {"name": "Curl con Mancuernas Alterno", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 4},
            {"name": "Curl Martillo", "sets": 3, "reps": "12", "rest_seconds": 45, "order_index": 5},
        ],
    },
    {
        "title": "Pierna Completa",
        "day_of_week": "Miércoles",
        "muscle_group": "Piernas / Glúteos",
        "description": "Entrenamiento completo de tren inferior: cuádriceps, isquiotibiales y glúteos.",
        "exercises": [
            {"name": "Sentadilla con Barra", "sets": 4, "reps": "10", "rest_seconds": 120, "order_index": 0},
            {"name": "Prensa de Piernas", "sets": 4, "reps": "12", "rest_seconds": 90, "order_index": 1},
            {"name": "Extensión de Piernas en Máquina", "sets": 3, "reps": "15", "rest_seconds": 60, "order_index": 2},
            {"name": "Peso Muerto Rumano", "sets": 3, "reps": "12", "rest_seconds": 90, "order_index": 3},
            {"name": "Curl de Piernas Tumbado", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 4},
            {"name": "Elevación de Talones (Gemelos)", "sets": 4, "reps": "20", "rest_seconds": 45, "order_index": 5},
        ],
    },
    {
        "title": "Hombro y Trapecio",
        "day_of_week": "Jueves",
        "muscle_group": "Hombros / Trapecios",
        "description": "Trabajo completo del deltoides (anterior, lateral, posterior) y trapecio.",
        "exercises": [
            {"name": "Press Militar con Barra", "sets": 4, "reps": "10", "rest_seconds": 90, "order_index": 0},
            {"name": "Elevaciones Laterales con Mancuernas", "sets": 4, "reps": "15", "rest_seconds": 60, "order_index": 1},
            {"name": "Elevaciones Frontales con Mancuernas", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 2},
            {"name": "Pájaros (Elevaciones Posteriores)", "sets": 3, "reps": "15", "rest_seconds": 60, "order_index": 3},
            {"name": "Encogimientos de Hombros (Shrugs)", "sets": 4, "reps": "15", "rest_seconds": 60, "order_index": 4},
        ],
    },
    {
        "title": "Cardio y Core",
        "day_of_week": "Viernes",
        "muscle_group": "Abdomen / Cardio",
        "description": "Sesión de intervalos cardio y trabajo de core para definición y resistencia.",
        "exercises": [
            {"name": "HIIT en Caminadora o Bicicleta", "sets": 1, "reps": "20 min", "rest_seconds": 0, "order_index": 0},
            {"name": "Plancha Abdominal", "sets": 3, "reps": "45 seg", "rest_seconds": 30, "order_index": 1},
            {"name": "Crunch Abdominal", "sets": 4, "reps": "20", "rest_seconds": 45, "order_index": 2},
            {"name": "Elevación de Piernas Colgado", "sets": 3, "reps": "15", "rest_seconds": 60, "order_index": 3},
            {"name": "Bicicleta Abdominal", "sets": 3, "reps": "30", "rest_seconds": 45, "order_index": 4},
            {"name": "Rueda Abdominal (Ab Wheel)", "sets": 3, "reps": "10", "rest_seconds": 60, "order_index": 5},
        ],
    },
    {
        "title": "Full Body",
        "day_of_week": "Sábado",
        "muscle_group": "Cuerpo completo",
        "description": "Entrenamiento funcional de cuerpo completo, ideal para cierre de semana.",
        "exercises": [
            {"name": "Sentadilla Goblet con Mancuerna", "sets": 3, "reps": "15", "rest_seconds": 60, "order_index": 0},
            {"name": "Peso Muerto con Mancuernas", "sets": 3, "reps": "12", "rest_seconds": 75, "order_index": 1},
            {"name": "Press de Banca con Mancuernas", "sets": 3, "reps": "12", "rest_seconds": 75, "order_index": 2},
            {"name": "Remo con Mancuernas", "sets": 3, "reps": "12", "rest_seconds": 60, "order_index": 3},
            {"name": "Burpees", "sets": 3, "reps": "10", "rest_seconds": 60, "order_index": 4},
            {"name": "Plancha con Toque de Hombro", "sets": 3, "reps": "20", "rest_seconds": 45, "order_index": 5},
        ],
    },
]


@click.command("seed-db")
@with_appcontext
def seed_db():
    """Carga las rutinas preestablecidas en la base de datos."""
    existing = Routine.query.filter_by(is_preset=True).count()
    if existing > 0:
        click.echo(f"⚠️  Ya existen {existing} rutinas preset. Omitiendo seed.")
        return

    for r_data in PRESET_ROUTINES:
        routine = Routine(
            title=r_data["title"],
            day_of_week=r_data["day_of_week"],
            muscle_group=r_data["muscle_group"],
            description=r_data["description"],
            is_preset=True,
        )
        db.session.add(routine)
        db.session.flush()

        for e_data in r_data["exercises"]:
            exercise = Exercise(
                routine_id=routine.id,
                name=e_data["name"],
                sets=e_data["sets"],
                reps=e_data["reps"],
                rest_seconds=e_data["rest_seconds"],
                order_index=e_data["order_index"],
            )
            db.session.add(exercise)

    db.session.commit()
    click.echo(f"✅ {len(PRESET_ROUTINES)} rutinas preestablecidas cargadas correctamente.")
