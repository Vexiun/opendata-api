import csv
import io
from urllib.request import urlopen

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction

from licenses.models import License
from licenses.parser import parse

DATA_URL = "https://data.gov.ru/portal-back/api/v1/storage?id=26742636-86ce-47a1-af41-372711478b50"


def download(url):
    with urlopen(url, timeout=30) as response:
        return response.read().decode("utf-8")


class Command(BaseCommand):
    help = "Parse csv file"

    def add_arguments(self, parser):
        parser.add_argument(
            "--url", nargs="?", const=DATA_URL, help="Скачать CSV вместо локального файла"
        )

    def handle(self, *args, **options):
        url = options["url"]
        path_file = settings.BASE_DIR / "data" / "detective_licenses.csv"
        try:
            if url:
                text = download(url)
            else:
                text = path_file.read_text(encoding="utf-8")

            reader = csv.DictReader(io.StringIO(text))
            parsed = parse(reader)

            if not parsed:
                raise CommandError("CSV has no records, database was not changed")
            with transaction.atomic():
                with connection.cursor() as cursor:
                    cursor.execute("TRUNCATE licenses RESTART IDENTITY")
                License.objects.bulk_create(parsed)

            self.stdout.write("Successfully parsed licenses, all objects: {}".format(len(parsed)))
        except FileNotFoundError as e:
            raise CommandError("File detective_licenses.csv not found") from e
        except OSError as e:
            raise CommandError(f"Failed to download file: {e}") from e
        except KeyError as e:
            raise CommandError(f"Column not found: {e}") from e
