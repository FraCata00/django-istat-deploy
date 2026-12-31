#!/bin/sh
set -e

exec gunicorn config.wsgi:application \
--bind 0.0.0.0:${PORT:-8000} \
--workers 1 \
--worker-class gthread \
--threads 4 \
--max-requests 1000 \
--max-requests-jitter 100 \
--timeout 120 \
--no-control-socket \
--access-logfile - \
--error-logfile -
