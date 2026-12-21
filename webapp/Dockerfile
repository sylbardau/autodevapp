FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dépendances installées avant le code pour profiter du cache Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du projet Django
COPY . .

# Fichiers statiques collectés au build (valeur factice, uniquement pour ce build)
RUN DJANGO_SECRET_KEY=build-only python manage.py collectstatic --noinput

# Utilisateur non root pour l'exécution
RUN adduser --disabled-password --gecos "" appuser
USER appuser

EXPOSE 8000

CMD ["gunicorn", "dockngo.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]