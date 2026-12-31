# CLAUDE.md

The public API at `djangoistat.koyeb.app`: a small Django project around the package [`django-istat-italian-places`](https://github.com/FraCata00/django-istat-italian-places). Models, URLs, filters and serializers are in the package: fix them there. Here are the settings, the Docker image and what only the public API needs.

## Commands

The README has the setup. Then:

```sh
python manage.py test
ruff check . && ruff format .
```

CI builds the image, runs the tests inside it and calls its API.

## The data is in the image

- The `Dockerfile` downloads the ISTAT list during the build, into `istat.sqlite3`. The container only reads it, as the user `nobody`: code that writes to the database or to a file fails in production.
- Docker reuses a layer when its files have not changed. A commit that changes a file copied into the image downloads the list again. The packages are installed again only if `requirements.txt` changes: to take a new version of the package, raise its minimum there.
- A new build can change the `id` of a place. The `code` of ISTAT stays.

## What must keep working

- The README of the package and the portfolio (`fracata00.github.io`) link to `/comuni_italiani/comuni/?search=roma`, and the portfolio draws its map from the API with `page_size=500`.
- `config/sqlite.py` replaces the `LIKE` of SQLite, which ignores the case of ASCII letters only. It assumes that every filter is a "contains": with a `startswith` it would give wrong results.
- The documentation at `/` is [Scalar](https://github.com/scalar/scalar), loaded from jsDelivr: in `docs.html`, change its version and its `integrity` hash together, then open the page and press "Test". The descriptions of the filters come from the package; the titles and the example are in `config/openapi.py`.
- There are no users, sessions or admin. `django.contrib.auth` is installed only for the migrations of the package.
- Django stays on the LTS version.

## Errors

`{"error": "Bad Request (400)"}` means that the `Host` of the request is not in `ALLOWED_HOSTS`: the log says which one. A wrong filter gives the name of the filter instead.

## Git

Branch from `main` and open a PR. Koyeb deploys every push to `main`. Commits are one line in English, Conventional Commits style. Pin GitHub Actions to a commit SHA, with the version in a comment.

To update the package or the data, use the `update-api` skill.
