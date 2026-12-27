# 🚀 Django ISTAT Deployment
[![Deploy to Koyeb](https://www.koyeb.com/static/images/deploy/button.svg)](https://app.koyeb.com/deploy?type=git&repository=github.com/FraCata00/django-istat-deploy&branch=main&name=django-istat-deploy)

Production-ready deployment setup for the **Django ISTAT Italian Places** project.

---

## 📌 Overview

This repository contains the configuration and setup required to deploy the Django ISTAT backend in a production-like environment.

It focuses on:

- Containerization
- Environment configuration
- Deployment workflow

---

## 🧠 Tech Stack

- Docker
- Docker Compose
- PostgreSQL
- Django

---

## 🐳 Services

The system is composed of:

- **web** → Django application
- **db** → PostgreSQL database

---

## ⚙️ Setup & Run

```bash
git clone https://github.com/FraCata00/django-istat-deploy.git
cd django-istat-deploy

docker-compose up --build -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py import_istat_data --force
```

---

## 🔐 Environment Variables

`docker-compose.yml` already sets them for local use. Set them on the host:

| Variable | Required | Notes |
|---|---|---|
| `DJANGO_SECRET_KEY` | yes | |
| `ALLOWED_HOSTS` | yes | comma-separated |
| `DATABASE_URL` | yes | `postgres://user:password@host:5432/name`; without it, a SQLite file inside the container |
| `DJANGO_DEBUG` | no | default `false` |
| `THROTTLE_ANON_RATE` | no | default `200/hour` |

At every start, `entrypoint.sh` runs the migrations and `python manage.py update_istat_data`, which imports the ISTAT data if the database is empty or has rows from the old ISTAT file, and deletes the places that no longer exist. If the import fails, the API starts with the data it has. To import again by hand, run `python manage.py import_istat_data --force`.

---

## 📡 Application Access

- Public API: https://djangoistat.koyeb.app
- Local API: http://localhost:8000/comuni_italiani/
- Health: `/health/`, and `/health/db/`, which also queries the database

---

>Main project: https://github.com/FraCata00/django-istat-italian-places
