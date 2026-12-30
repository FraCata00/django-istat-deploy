from django.apps import AppConfig


class ApiConfig(AppConfig):
    name = "config"

    def ready(self):
        # Before the first connection to the database, which it has to change.
        import config.sqlite  # noqa: F401
