import json
from pathlib import Path

from django.core.management.base import BaseCommand

from scholarships.models import Source


class Command(BaseCommand):
    help = "Load scholarship sources from a JSON file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--path",
            default="scholarships/data/sources.json",
            help="Path to sources.json",
        )
        parser.add_argument(
            "--activate",
            action="store_true",
            help="Force all sources to active=True",
        )

    def handle(self, *args, **options):
        path = Path(options["path"]).expanduser()
        if not path.exists():
            raise FileNotFoundError(f"Sources file not found: {path}")

        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, list):
            raise ValueError("sources.json must be a list")

        created = 0
        updated = 0
        for entry in payload:
            if not isinstance(entry, dict):
                continue
            name = entry.get("name")
            if not name:
                continue
            defaults = {
                "source_type": entry.get("source_type", "json_url"),
                "location": entry.get("location", ""),
                "parser_name": entry.get("parser_name", "json_list_v1"),
                "field_map": entry.get("field_map") or {},
                "fetch_frequency": entry.get("fetch_frequency", "adhoc"),
                "trust_level": entry.get("trust_level", 3),
                "active": bool(entry.get("active", False)),
            }
            if options["activate"]:
                defaults["active"] = True

            obj, was_created = Source.objects.update_or_create(name=name, defaults=defaults)
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(self.style.SUCCESS(f"Sources loaded. Created {created}, updated {updated}."))
