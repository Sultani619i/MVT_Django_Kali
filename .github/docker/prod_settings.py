import os

from .settings import *  # noqa: F401,F403

DEBUG = os.environ.get("DJANGO_DEBUG", "0") == "1"
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY") or SECRET_KEY  # noqa: F405
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "*").split(",")

# Serve static files (admin CSS etc.) from gunicorn.
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")  # noqa: F405
STATIC_ROOT = BASE_DIR / "staticfiles"  # noqa: F405

# SQLite lives on a Docker volume so data survives redeploys.
DATABASES["default"]["NAME"] = os.environ.get("SQLITE_PATH", "/data/db.sqlite3")  # noqa: F405
