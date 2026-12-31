from importlib.metadata import version

from comuni_italiani.models import Comune, Provincia, Regione
from django.test import TestCase, override_settings

from config.openapi import ROMA, TITLES


@override_settings(ALLOWED_HOSTS=["testserver"])
class ApiTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        region = Regione.objects.create(code="08", denomination="Emilia-Romagna", geographic_partition="Nord-est")
        province = Provincia.objects.create(
            region=region, code="040", denomination="Forlì-Cesena", geographic_partition="Nord-est", auto_code="FC"
        )
        Comune.objects.create(province=province, code="040012", progressive=12, denomination="Forlì")

    def names(self, query):
        response = self.client.get(f"/comuni_italiani/comuni/?{query}")
        return [comune["denomination"] for comune in response.json()["results"]]

    def test_search_ignores_the_case_of_accented_letters(self):
        self.assertEqual(self.names("search=FORLÌ"), ["Forlì"])
        self.assertEqual(self.names("denomination=forlì"), ["Forlì"])
        self.assertEqual(self.names("search=%25"), [])

    def test_lists_answer(self):
        for name in ("regioni", "province", "comuni"):
            with self.subTest(name):
                self.assertEqual(self.client.get(f"/comuni_italiani/{name}/").json()["count"], 1)

    def test_documentation(self):
        self.assertContains(self.client.get("/"), "Scalar.createApiReference")
        self.assertRedirects(self.client.get("/api/schema/swagger-ui/"), "/")

    def test_schema(self):
        schema = self.client.get("/api/schema/?format=json&lang=en").json()
        self.assertEqual(schema["info"]["version"], version("django-istat-italian-places"))
        self.assertNotIn("securitySchemes", schema["components"])
        self.assertEqual(TITLES.keys(), schema["paths"].keys())
        # The descriptions come from the package.
        for path, item in schema["paths"].items():
            for parameter in item["get"].get("parameters", []):
                with self.subTest(path, parameter=parameter["name"]):
                    self.assertTrue(parameter.get("description"))

    def test_the_example_has_the_fields_of_the_api(self):
        comune = self.client.get("/comuni_italiani/comuni/").json()["results"][0]
        self.assertEqual(ROMA.keys(), comune.keys())
        self.assertEqual(ROMA["province"].keys(), comune["province"].keys())

    def test_health(self):
        self.assertEqual(self.client.get("/health/").json(), {"status": "ok"})
