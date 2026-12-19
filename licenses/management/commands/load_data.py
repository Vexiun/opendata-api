import csv

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction

from licenses.models import License
from licenses.parser import parse


class Command(BaseCommand):
    help = "Parse csv file"

    def handle(self, *args, **options):
        path_file = settings.BASE_DIR / "data" / "detective_licenses.csv"
        try:
            with open(path_file, "r", encoding="utf-8", newline="") as csvfile:
                reader = csv.DictReader(csvfile)
                parsed = parse(reader)

                with transaction.atomic():
                    with connection.cursor() as cursor:
                        cursor.execute("TRUNCATE licenses RESTART IDENTITY")
                    License.objects.bulk_create(parsed)

                self.stdout.write(
                    "Successfully parsed licenses, all objects: {}".format(len(parsed))
                )
        except FileNotFoundError as e:
            raise CommandError("File detective_licenses.csv not found") from e
