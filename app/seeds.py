import click
from flask import Flask
from app import db
from app.models.routine import Routine, Exercise

PRESET_ROUTINES = [
    {
        'title': 'Pecho y Tríceps',
        'day_of_week': 'Lunes',
        'muscle_group': 'Pecho / Tríceps',
        'description': 'Rutina clásica de empuje para desarrollar pecho y tríceps.',
        'exercises': [
            {'name': 'Press de banca con barra',      'sets': 4, 'reps': '10',    'rest_seconds': 90,  'notes': 'Agarre medio, baja controlado'},
            {'name': 'Press inclinado mancuernas',    'sets': 3, 'reps': '12',    'rest_seconds': 75,  'notes': 'Ángulo 30-45 grados'},
            {'name': 'Aperturas en polea baja',       'sets': 3, 'reps': '14',    'rest_seconds': 60,  'notes': 'Enfoca la contracción del pecho'},
            {'name': 'Fondos en paralelas',           'sets': 3, 'reps': '10-12', 'rest_seconds': 60,  'notes': 'Cuerpo ligeramente inclinado'},
            {'name': 'Press francés con barra EZ',    'sets': 3, 'reps': '12',    'rest_seconds': 60,  'notes': 'Codos fijos apuntando al techo'},
            {'name': 'Extensión de tríceps en polea', 'sets': 3, 'reps': '15',    'rest_seconds': 45,  'notes': 'Squeeze al bajar'},
        ]
    },
    {
        'title': 'Espalda y Bíceps',
        'day_of_week': 'Martes',
        'muscle_group': 'Espalda / Bíceps',
        'description': 'Jornada de tracción para espalda ancha y bíceps fuertes.',
        'exercises': [
            {'name': 'Peso muerto convencional',      'sets': 4, 'reps': '8',     'rest_seconds': 120, 'notes': 'Espalda neutral, empuja el suelo'},
            {'name': 'Remo con barra',                'sets': 4, 'reps': '10',    'rest_seconds': 90,  'notes': 'Torso a 45 grados'},
            {'name': 'Jalón al pecho en polea',       'sets': 3, 'reps': '12',    'rest_seconds': 75,  'notes': 'Agarre ancho, lleva barra al esternón'},
            {'name': 'Remo en polea sentado',         'sets': 3, 'reps': '12',    'rest_seconds': 60,  'notes': 'Aprieta escápulas al final'},
            {'name': 'Curl de bíceps con barra',      'sets': 3, 'reps': '12',    'rest_seconds': 60,  'notes': 'Codos fijos a los costados'},
            {'name': 'Curl martillo mancuernas',      'sets': 3, 'reps': '12',    'rest_seconds': 45,  'notes': 'Alternado'},
        ]
    },
    {
        'title': 'Pierna y Glúteos',
        'day_of_week': 'Miércoles',
        'muscle_group': 'Piernas / Glúteos',
        'description': 'El día más intenso. Trabaja cuádriceps, femorales y glúteos.',
        'exercises': [
            {'name': 'Sentadilla con barra',          'sets': 5, 'reps': '8',     'rest_seconds': 120, 'notes': 'Paralela o más abajo'},
            {'name': 'Prensa de piernas',             'sets': 4, 'reps': '12',    'rest_seconds': 90,  'notes': 'Pies a la anchura de hombros'},
            {'name': 'Zancadas con mancuernas',       'sets': 3, 'reps': '12 c/p','rest_seconds': 75,  'notes': 'Rodilla trasera casi toca el suelo'},
            {'name': 'Extensión de cuádriceps',       'sets': 3, 'reps': '15',    'rest_seconds': 60,  'notes': 'Unilateral para simetría'},
            {'name': 'Peso muerto rumano',            'sets': 4, 'reps': '10',    'rest_seconds': 90,  'notes': 'Estira isquiotibiales al bajar'},
            {'name': 'Hip thrust con barra',          'sets': 4, 'reps': '12',    'rest_seconds': 75,  'notes': 'Máxima contracción arriba'},
        ]
    },
    {
        'title': 'Hombro y Trapecio',
        'day_of_week': 'Jueves',
        'muscle_group': 'Hombros / Trapecios',
        'description': 'Rutina para hombros anchos y trapecio definido.',
        'exercises': [
            {'name': 'Press militar con barra',       'sets': 4, 'reps': '10',    'rest_seconds': 90,  'notes': 'De pie o sentado'},
            {'name': 'Elevaciones laterales',         'sets': 4, 'reps': '15',    'rest_seconds': 60,  'notes': 'Codos ligeramente doblados'},
            {'name': 'Elevaciones frontales',         'sets': 3, 'reps': '12',    'rest_seconds': 60,  'notes': 'Alternado con disco'},
            {'name': 'Pájaros en máquina',            'sets': 3, 'reps': '15',    'rest_seconds': 60,  'notes': 'Deltoides posterior'},
            {'name': 'Encogimientos de hombros',      'sets': 4, 'reps': '12',    'rest_seconds': 60,  'notes': 'Con mancuernas pesadas'},
            {'name': 'Remo al mentón',                'sets': 3, 'reps': '12',    'rest_seconds': 60,  'notes': 'Agarre medio'},
        ]
    },
    {
        'title': 'Cardio y Core',
        'day_of_week': 'Viernes',
        'muscle_group': 'Abdomen / Cardio',
        'description': 'Quema grasa y define el core con este entrenamiento HIIT + abdominales.',
        'exercises': [
            {'name': 'HIIT en caminadora',            'sets': 1, 'reps': '20 min','rest_seconds': 0,   'notes': '30s sprint / 90s trote'},
            {'name': 'Plancha frontal',               'sets': 4, 'reps': '45 seg','rest_seconds': 30,  'notes': 'Cuerpo en línea recta'},
            {'name': 'Crunch abdominal',              'sets': 3, 'reps': '20',    'rest_seconds': 45,  'notes': 'Exhala al subir'},
            {'name': 'Elevaciones de piernas',        'sets': 3, 'reps': '15',    'rest_seconds': 45,  'notes': 'Cuelga de barra'},
            {'name': 'Bicicleta abdominal',           'sets': 3, 'reps': '20 c/l','rest_seconds': 30,  'notes': 'Codo toca rodilla'},
            {'name': 'Mountain climbers',             'sets': 3, 'reps': '30 seg','rest_seconds': 30,  'notes': 'Ritmo rápido'},
        ]
    },
    {
        'title': 'Full Body',
        'day_of_week': 'Sábado',
        'muscle_group': 'Cuerpo Completo',
        'description': 'Entrena todos los grupos musculares en una sola sesión intensa.',
        'exercises': [
            {'name': 'Sentadilla goblet',             'sets': 4, 'reps': '12',    'rest_seconds': 60,  'notes': 'Con kettlebell o mancuerna'},
            {'name': 'Press de banca',                'sets': 3, 'reps': '10',    'rest_seconds': 75,  'notes': 'Empuje de pecho'},
            {'name': 'Remo con mancuerna',            'sets': 3, 'reps': '12 c/b','rest_seconds': 60,  'notes': 'Apoya rodilla en banco'},
            {'name': 'Press de hombro mancuernas',    'sets': 3, 'reps': '12',    'rest_seconds': 60,  'notes': 'Sentado o de pie'},
            {'name': 'Hip thrust bodyweight',         'sets': 3, 'reps': '15',    'rest_seconds': 45,  'notes': 'Pausa de 1 segundo arriba'},
            {'name': 'Burpees',                       'sets': 3, 'reps': '10',    'rest_seconds': 60,  'notes': 'A tu ritmo, forma perfecta'},
        ]
    },
]


def register_commands(app: Flask):
    @app.cli.command('seed-db')
    def seed_db():
        """Carga las rutinas preestablecidas en la base de datos."""
        click.echo('Cargando rutinas preestablecidas...')

        existing = Routine.query.filter_by(is_preset=True).count()
        if existing > 0:
            click.echo(f'Ya existen {existing} rutinas preset. Usa --reset para recargar.')
            return

        for r_data in PRESET_ROUTINES:
            routine = Routine(
                user_id=None,
                title=r_data['title'],
                day_of_week=r_data['day_of_week'],
                muscle_group=r_data['muscle_group'],
                description=r_data.get('description', ''),
                is_preset=True,
                ai_generated=False,
            )
            db.session.add(routine)
            db.session.flush()

            for idx, ex_data in enumerate(r_data['exercises']):
                exercise = Exercise(
                    routine_id=routine.id,
                    name=ex_data['name'],
                    sets=ex_data['sets'],
                    reps=str(ex_data['reps']),
                    rest_seconds=ex_data['rest_seconds'],
                    notes=ex_data.get('notes', ''),
                    order_index=idx,
                )
                db.session.add(exercise)

        db.session.commit()
        click.echo(f'✅ {len(PRESET_ROUTINES)} rutinas cargadas exitosamente.')
