# SmartGym AI 💪

Plataforma de rutinas de ejercicio impulsada por Inteligencia Artificial.

## Stack
- **Backend**: Python + Flask + SQLAlchemy
- **Base de datos**: PostgreSQL (SQLite para desarrollo)
- **APIs**: OpenAI, YouTube Data API v3, OpenWeatherMap

## Instalación rápida

```bash
# 1. Crear entorno virtual
python -m venv venv
source venv/bin/activate   # Mac/Linux
# venv\Scripts\activate   # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar variables de entorno
cp .env.example .env
# Edita .env con tus API Keys

# 4. Inicializar base de datos
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 5. Cargar rutinas preestablecidas
flask seed-db

# 6. Correr servidor
flask run
```

Abre http://localhost:5000 🚀
