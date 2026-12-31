from django.http import JsonResponse
from django.urls import include, path
from django.views.generic import RedirectView, TemplateView
from drf_spectacular.views import SpectacularAPIView

handler400 = "rest_framework.exceptions.bad_request"
handler500 = "rest_framework.exceptions.server_error"


# https://github.com/scalar/scalar/blob/main/documentation/configuration.md
SCALAR = {
    # In English, like the rest of the page: the messages of the API are in Italian.
    "url": "/api/schema/?format=json&lang=en",
    "withDefaultFonts": False,
    "telemetry": False,
    "showDeveloperTools": "never",
    "hideClientButton": True,
    "agent": {"disabled": True},
    "mcp": {"disabled": True},
    "defaultHttpClient": {"targetKey": "shell", "clientKey": "curl"},
}


def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("health/", health),
    path("comuni_italiani/", include("comuni_italiani.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("", TemplateView.as_view(template_name="docs.html", extra_context={"options": SCALAR}), name="docs"),
    # The address of the documentation until 2026.
    path("api/schema/swagger-ui/", RedirectView.as_view(pattern_name="docs")),
]
