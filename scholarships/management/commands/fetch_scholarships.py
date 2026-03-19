from django.core.management.base import BaseCommand

from scholarships.models import Source
from scholarships.services import DATA_PATH, sync_scholarships


class Command(BaseCommand):
    help = "Fetch scholarships from registered sources."

    def add_arguments(self, parser):
        parser.add_argument("--country", default="", help="Filter by country")
        parser.add_argument("--level", default="", help="Filter by degree level")
        parser.add_argument("--field-of-study", default="", help="Filter by field of study")
        parser.add_argument(
            "--seed-default-source",
            action="store_true",
            help="Create a local sample data source if none exist",
        )

    def handle(self, *args, **options):
        if options["seed_default_source"] and not Source.objects.exists():
            Source.objects.create(
                name="Local sample data",
                source_type="local_file",
                location=str(DATA_PATH),
                parser_name="json_list_v1",
                fetch_frequency="adhoc",
                trust_level=1,
            )
            self.stdout.write(self.style.SUCCESS("Seeded default local source."))

        criteria = {
            "country": options["country"],
            "level": options["level"],
            "field_of_study": options["field_of_study"],
        }
        updated = list(sync_scholarships(criteria))
        self.stdout.write(self.style.SUCCESS(f"Fetched {len(updated)} scholarships."))
