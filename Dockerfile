FROM python:3.12-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=config.settings

WORKDIR /app

COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir --no-index --find-links=/wheels /wheels/*.whl

COPY . .

# The data is part of the image: a new build downloads the current ISTAT list.
RUN export DJANGO_SECRET_KEY=build-time-placeholder \
    && python manage.py collectstatic --noinput --skip-checks \
    && python manage.py migrate --noinput \
    && python manage.py import_istat_data --force

RUN chmod +x entrypoint.sh

# The API only reads its files.
USER nobody

EXPOSE 8000
CMD ["./entrypoint.sh"]
