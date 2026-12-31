"""What the documentation adds to the schema of the package: titles, groups and a real example."""

TITLES = {
    "/comuni_italiani/regioni/": "List the regions",
    "/comuni_italiani/regioni/{id}/": "One region",
    "/comuni_italiani/province/": "List the provinces",
    "/comuni_italiani/province/{id}/": "One province, with its municipalities",
    "/comuni_italiani/comuni/": "List and search the municipalities",
    "/comuni_italiani/comuni/{id}/": "One municipality",
}

ROMA = {
    "id": 4718,
    "province": {
        "id": 58,
        "code": "058",
        "denomination": "Roma",
        "geographic_partition": "Centro",
        "auto_code": "RM",
    },
    "code": "058091",
    "progressive": 91,
    "denomination": "Roma",
    "geographic_partition": "Centro",
}


def complete(result, **kwargs):
    result["tags"] = [
        {"name": "comuni", "description": "The municipalities."},
        {"name": "province", "description": "The provinces and the metropolitan cities."},
        {"name": "regioni", "description": "The regions."},
    ]
    for path, title in TITLES.items():
        result["paths"][path]["get"]["summary"] = title

    def answer(path):
        return result["paths"][path]["get"]["responses"]["200"]["content"]["application/json"]

    answer("/comuni_italiani/comuni/")["example"] = {"count": 1, "next": None, "previous": None, "results": [ROMA]}
    answer("/comuni_italiani/comuni/{id}/")["example"] = ROMA
    return result
