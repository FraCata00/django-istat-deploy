import re

from django.db.backends.signals import connection_created
from django.dispatch import receiver


def like(pattern, value, escape):
    # Every filter of the API is a "contains", so the pattern is always %text%.
    text = re.sub(r"\\(.)", r"\1", pattern[1:-1])
    return value is not None and text.lower() in value.lower()


@receiver(connection_created)
def replace_like(connection, **kwargs):
    """The LIKE of SQLite ignores the case of ASCII letters only: FORLÌ would not find Forlì."""
    connection.connection.create_function("like", 3, like, deterministic=True)
