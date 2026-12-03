FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn whitenoise

COPY . .

# Production settings live in .github/docker so the project's own files stay untouched.
COPY .github/docker/prod_settings.py product_system/prod_settings.py
ENV DJANGO_SETTINGS_MODULE=product_system.prod_settings

RUN python manage.py collectstatic --noinput && mkdir -p /data

EXPOSE 8000

CMD ["sh", "-c", "python manage.py makemigrations --noinput && python manage.py migrate --noinput && gunicorn product_system.wsgi:application --bind 0.0.0.0:8000 --workers 2"]
