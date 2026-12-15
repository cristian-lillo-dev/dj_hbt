# Instrucciones Simples — API de Registro de Hábitos

Proyecto en **Django + DRF + PostgreSQL** listo para desplegar en **Railway** sin `.env`, sin `.venv` y sin instalar dependencias en local.

---

## 1. Estructura del Proyecto

```text
dj_habits/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── habits/
│   ├── migrations/
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── signals.py
│   ├── urls.py
│   └── views.py
├── .gitignore
├── INSTRUCCIONES.md
├── manage.py
├── Procfile
└── requirements.txt
```

---

## 2. Pasos de Creación y Despliegue

| Paso | Archivo / Acción | Qué hacer |
| :--- | :--- | :--- |
| **1** | Carpetas | Crear `dj_habits/config` y `dj_habits/habits/migrations`. |
| **2** | `requirements.txt` | Agregar `Django`, `djangorestframework`, `gunicorn`, `whitenoise`, `psycopg[binary]` y `dj-database-url`. |
| **3** | `Procfile` | Escribir: `web: python manage.py makemigrations --noinput && python manage.py migrate --noinput && gunicorn config.wsgi:application --bind 0.0.0.0:$PORT` |
| **4** | `config/settings.py` | Leer `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` y `DATABASE_URL` con `os.environ` y `dj_database_url` (sin `.env`). |
| **5** | `habits/` | Definir `UserProfile`, `Habit` y `HabitLog` en `models.py`, la señal `post_save` en `signals.py` y las rutas CRUD en `views.py` y `urls.py`. |
| **6** | GitHub | Subir el proyecto al repositorio sin `.venv` ni `.env`. |
| **7** | Railway | Conectar el repo, agregar **PostgreSQL** y configurar las variables: `DATABASE_URL=${{Postgres.DATABASE_URL}}`, `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS=.railway.app`. |

---

## 3. Endpoints Principales

| Método | Ruta | Función |
| :--- | :--- | :--- |
| `GET`, `POST` | `/api/habits/` | Listar o crear hábitos del usuario autenticado. |
| `GET`, `PATCH`, `DELETE` | `/api/habits/{id}/` | Ver, editar o desactivar un hábito. |
| `GET`, `POST` | `/api/habits/{id}/logs/` | Ver historial o registrar cumplimiento diario. |
| `GET` | `/api/habits/{id}/stats/` | Consultar racha actual, mejor racha y cumplimiento. |
| `GET` | `/api/dashboard/` | Ver resumen de hábitos activos del día. |