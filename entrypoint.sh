#!/bin/sh
set -e

echo "Applying migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

# Only when the database is empty or has rows that are not in the current ISTAT file.
python manage.py update_istat_data || echo "ISTAT import failed: starting with the data already in the database"

echo "Starting Gunicorn..."
exec gunicorn config.wsgi:application \
--bind 0.0.0.0:${PORT:-8000} \
--workers 1 \
--worker-class gthread \
--threads 4 \
--max-requests 1000 \
--max-requests-jitter 100 \
--timeout 120 \
--access-logfile - \
--error-logfile -
