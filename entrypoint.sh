#!/bin/sh
set -e

echo "Applying migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

comuni=$(python manage.py shell -c "from comuni_italiani.models import Comune; print(Comune.objects.count())" | tail -n 1)
if [ "$comuni" = "0" ]; then
  echo "Empty database: importing the ISTAT data..."
  python manage.py import_istat_data --force
fi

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
