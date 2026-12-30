# django-istat-deploy

The public API of [django-istat-italian-places](https://github.com/FraCata00/django-istat-italian-places): the regions, provinces and municipalities of Italy, from the [official ISTAT list](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/). It is free and needs no key.

- [Documentation of the API](https://djangoistat.koyeb.app/api/schema/swagger-ui/), where you can try it
- [An example](https://djangoistat.koyeb.app/comuni_italiani/comuni/?search=roma)

The service sleeps when nobody uses it, so the first answer can take a few seconds.

## Use it

```sh
curl "https://djangoistat.koyeb.app/comuni_italiani/comuni/?search=roma&page_size=1"
```

```json
{
  "count": 42,
  "next": "https://djangoistat.koyeb.app/comuni_italiani/comuni/?page=2&page_size=1&search=roma",
  "previous": null,
  "results": [
    {
      "id": 4718,
      "province": {
        "id": 58,
        "code": "058",
        "denomination": "Roma",
        "geographic_partition": "Centro",
        "auto_code": "RM"
      },
      "code": "058091",
      "progressive": 91,
      "denomination": "Roma",
      "geographic_partition": "Centro"
    }
  ]
}
```

| Address | Content |
|---|---|
| `/comuni_italiani/regioni/` | Regions, with their provinces |
| `/comuni_italiani/province/` | Provinces; the page of one lists its municipalities |
| `/comuni_italiani/comuni/` | Municipalities, with their province |

The [README of the package](https://github.com/FraCata00/django-istat-italian-places#api) lists the search and the filters. This API adds:

- **Pages** of 100 results. `page_size` changes it, up to 500.
- **A limit** of 200 requests an hour for each address. Over it, the answer is a 429.

Save the ISTAT `code` of a place, not its `id`: the `id` can change when the data is updated.

For a real project, install the package in your Django site, or run your own copy of this API.

## Run your own

You need Docker.

```sh
git clone https://github.com/FraCata00/django-istat-deploy.git
cd django-istat-deploy
docker compose up --build
```

The API is at <http://localhost:8000>.

There is no database server. The build of the image downloads the ISTAT list into a SQLite file, and the API only reads it.

To publish it, use any host that builds a `Dockerfile`, such as [Koyeb](https://app.koyeb.com/deploy?type=git&repository=github.com/FraCata00/django-istat-deploy&branch=main&name=django-istat-deploy). For Render there is `infra/render.yaml`. These are the variables:

| Variable | Required | Notes |
|---|---|---|
| `DJANGO_SECRET_KEY` | yes | a long random text |
| `ALLOWED_HOSTS` | yes | the domains of the API, separated by commas |
| `DJANGO_DEBUG` | no | `false` by default |
| `THROTTLE_ANON_RATE` | no | `200/hour` by default |
| `PORT` | no | `8000` by default |

## Update the data

Build the image again without the cache, and deploy it.

## Development

```sh
pip install -r requirements.txt -r requirements_dev.txt
export DJANGO_SECRET_KEY=dev DJANGO_DEBUG=true
python manage.py migrate
python manage.py import_istat_data --force
python manage.py runserver
python manage.py test
```

Models, filters and serializers are in the package: open an issue [there](https://github.com/FraCata00/django-istat-italian-places/issues) if a result is wrong.
