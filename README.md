# 💪 SmartGym AI

> Plataforma web de rutinas de ejercicio personalizadas, impulsada por Inteligencia Artificial.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat&logo=flask&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=flat&logo=postgresql&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o_mini-412991?style=flat&logo=openai&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-compatible-2496ED?style=flat&logo=docker&logoColor=white)

---

## 📸 Descripción

**SmartGym AI** es una aplicación web desarrollada con **Python + Flask** que combina tres APIs para ofrecer una experiencia de entrenamiento inteligente y personalizada:

- 🤖 **OpenAI API** — Genera rutinas personalizadas y actúa como entrenador virtual (chat)
- 🎥 **YouTube Data API v3** — Muestra videos tutoriales de cada ejercicio en streaming
- 🌤️ **OpenWeatherMap API** — Recomienda cardio indoor/outdoor según el clima de tu ciudad

El sistema incluye rutinas preestablecidas listas para usar desde el primer día, modo oscuro, y una arquitectura escalable pensada para crecer hacia un modelo SaaS o app exclusiva para gimnasios.

---

## ✨ Características principales

- Registro y login de usuarios con autenticación segura
- Generación de rutinas con IA según nivel, objetivo y días disponibles
- 6 rutinas preestablecidas (Pecho, Espalda, Pierna, Hombro, Cardio, Full Body)
- Videos de YouTube integrados por ejercicio
- Widget de clima en tiempo real
- Chat con el entrenador virtual "Alex" (GPT-4o mini)
- Modo claro / oscuro con persistencia
- Diseño responsive (mobile-friendly)
- Modo demo funcional sin necesidad de API keys

---

## 🛠️ Stack tecnológico

| Capa | Tecnología |
|------|-----------|
| Backend | Python 3.11, Flask 3, SQLAlchemy, Flask-Login |
| Base de datos | PostgreSQL 15 (Docker) |
| IA | OpenAI GPT-4o mini |
| Streaming | YouTube Data API v3 |
| Clima | OpenWeatherMap API |
| Frontend | HTML5, CSS3, Jinja2, Vanilla JS |
| Migraciones | Flask-Migrate (Alembic) |

---

## 🚀 Instalación y configuración

### Prerrequisitos

- Python 3.11+
- Docker Desktop
- Git

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/smartgym-ai.git
cd smartgym-ai
```

### 2. Crear entorno virtual

```bash
# Mac / Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
# Mac / Linux
cp .env.example .env

# Windows
copy .env.example .env
```

Edita el archivo `.env` con tus credenciales:

```env
FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY=tu-clave-secreta-aqui

DATABASE_URL=postgresql://postgres:postgres@localhost:5432/smartgym_db

OPENAI_API_KEY=sk-...
YOUTUBE_API_KEY=AIza...
OPENWEATHER_API_KEY=...
```

> **Nota:** Sin API keys el proyecto funciona en **modo demo** con datos de ejemplo. Puedes probarlo completo antes de conseguir las keys.

### 5. Levantar la base de datos con Docker

```bash
docker run --name smartgym-db \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=smartgym_db \
  -p 5432:5432 \
  -d postgres:15
```

Verifica que está corriendo:
```bash
docker ps
```

### 6. Aplicar migraciones

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 7. Cargar rutinas preestablecidas

```bash
flask seed-db
```

### 8. Correr el servidor

```bash
flask run
```

Abre tu navegador en → **http://localhost:5000**

---

## 📁 Estructura del proyecto

```
smartgym-ai/
├── app/
│   ├── __init__.py              ← Factory de la app Flask
│   ├── config.py                ← Configuraciones dev/prod
│   ├── seeds.py                 ← Datos iniciales (flask seed-db)
│   ├── models/
│   │   ├── user.py              ← Modelo Usuario
│   │   └── routine.py           ← Modelos Rutina y Ejercicio
│   ├── routes/
│   │   ├── main.py              ← Landing page
│   │   ├── auth.py              ← Login / Registro / Perfil
│   │   ├── dashboard.py         ← Panel principal
│   │   ├── routines.py          ← CRUD rutinas + generación IA
│   │   ├── ai_chat.py           ← Endpoint chat (JSON API)
│   │   └── weather.py           ← Endpoint clima (JSON API)
│   ├── services/
│   │   ├── openai_service.py    ← Integración OpenAI
│   │   ├── youtube_service.py   ← Integración YouTube
│   │   └── weather_service.py   ← Integración OpenWeatherMap
│   ├── static/
│   │   ├── css/style.css        ← Estilos (light + dark mode)
│   │   └── js/main.js           ← Interactividad + chat
│   └── templates/               ← Jinja2 HTML templates
├── migrations/                  ← Migraciones Alembic
├── .env.example                 ← Plantilla de variables de entorno
├── requirements.txt
├── run.py                       ← Punto de entrada
└── README.md
```

---

## 🔑 Obtener API Keys (gratuitas)

| API | Dónde conseguirla | Plan gratuito |
|-----|-------------------|---------------|
| OpenAI | https://platform.openai.com/api-keys | $5 de crédito inicial |
| YouTube Data API v3 | https://console.cloud.google.com | 10,000 requests/día |
| OpenWeatherMap | https://openweathermap.org/api | 1,000 requests/día |

---

## 🐳 Comandos Docker útiles

```bash
# Iniciar la BD (después de reiniciar la PC)
docker start smartgym-db

# Detener la BD
docker stop smartgym-db

# Ver logs de la BD
docker logs smartgym-db

# Eliminar contenedor (para empezar de cero)
docker rm -f smartgym-db
```

---

## 🛣️ Roadmap

- [x] Autenticación de usuarios
- [x] Rutinas preestablecidas
- [x] Generación de rutinas con IA
- [x] Videos de YouTube por ejercicio
- [x] Widget de clima
- [x] Chat con entrenador IA
- [x] Modo oscuro
- [ ] Historial de progreso con gráficas
- [ ] Pagos con Stripe (plan premium)
- [ ] PWA para dispositivos móviles
- [ ] Panel B2B para administradores de gimnasios
- [ ] Integración con wearables

---

## 👨‍💻 Autor

Desarrollado como proyecto académico con proyección SaaS.

---

## 📄 Licencia

Este proyecto es de uso académico y personal.
