from comuni_italiani.models import Comune, Provincia
from comuni_italiani.utils.italian_localization import OLD_CODE
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction


class Command(BaseCommand):
    help = "Import the ISTAT data if the database is empty or has rows from the old ISTAT file"

    def handle(self, *args, **options):
        # Only the rows of the current file have this column.
        current = Comune.objects.filter(data__has_key=OLD_CODE)
        outdated = Comune.objects.exclude(pk__in=current.values("pk"))
        if current.exists() and not outdated.exists():
            self.stdout.write("The ISTAT data is up to date")
            return

        with transaction.atomic():
            call_command("import_istat_data", force=True, stdout=self.stdout)
            # The package keeps the places that no longer exist, for the projects that point to
            # them. Nothing points to them here.
            removed, _ = outdated.delete()
            empty, _ = Provincia.objects.filter(cities__isnull=True).delete()
        self.stdout.write(f"Places that no longer exist, deleted: {removed + empty}")
