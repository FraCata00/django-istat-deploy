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
- SQLite
- Django

---

## 🐳 Data

There is no database server. The build of the Docker image downloads the ISTAT list and saves it in a SQLite file inside the image, and the API only reads it.

To update the data, build the image again without the cache and deploy it. The `id` of a place can change in a new build: use the ISTAT `code` to recognise it.

---

## ⚙️ Setup & Run

```bash
git clone https://github.com/FraCata00/django-istat-deploy.git
cd django-istat-deploy

docker-compose up --build -d
```

---

## 🔐 Environment Variables

`docker-compose.yml` already sets them for local use. Set them on the host:

| Variable | Required | Notes |
|---|---|---|
| `DJANGO_SECRET_KEY` | yes | |
| `ALLOWED_HOSTS` | yes | comma-separated |
| `DJANGO_DEBUG` | no | default `false` |
| `THROTTLE_ANON_RATE` | no | default `200/hour` |

---

## 📡 Application Access

- Public API: https://djangoistat.koyeb.app
- Local API: http://localhost:8000/comuni_italiani/
- Health: `/health/`

---

>Main project: https://github.com/FraCata00/django-istat-italian-places
