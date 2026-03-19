from django.core.management.base import BaseCommand
from django.utils import timezone

from scholarships.fetchers.registry import FETCHERS
from scholarships.models import Source, SourceSnapshot
from scholarships.services import sync_normalized_entries


class Command(BaseCommand):
    help = "Fetch scholarships from public APIs using fetcher scripts."

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int, default=25, help="Items per fetcher")
        parser.add_argument("--dry-run", action="store_true", help="Do not write to DB")
        parser.add_argument(
            "--only",
            default="",
            help="Comma-separated fetcher keys to run (e.g. nih_reporter,openalex_funders)",
        )
        parser.add_argument(
            "--skip",
            default="",
            help="Comma-separated fetcher keys to skip",
        )

    def handle(self, *args, **options):
        limit = options["limit"]
        dry_run = options["dry_run"]

        only = {key.strip() for key in options["only"].split(",") if key.strip()}
        skip = {key.strip() for key in options["skip"].split(",") if key.strip()}

        for fetcher in FETCHERS:
            if only and fetcher.key not in only:
                continue
            if skip and fetcher.key in skip:
                continue
            self.stdout.write(f"Fetching {fetcher.name}...")
            fetched_at = timezone.now()
            source, _ = Source.objects.get_or_create(
                name=fetcher.name,
                defaults={
                    "source_type": fetcher.source_type,
                    "location": getattr(fetcher, "api_url", ""),
                    "parser_name": "fetcher_v1",
                    "fetch_frequency": "daily",
                    "trust_level": 3,
                    "active": True,
                },
            )

            try:
                entries = fetcher.fetch(limit=limit)
                if not dry_run:
                    sync_normalized_entries(entries, source=source)
                SourceSnapshot.objects.create(
                    source=source,
                    fetched_at=fetched_at,
                    status="success",
                    content_type="application/json",
                    raw_body=fetcher.dumps({"count": len(entries)}),
                )
                source.last_fetched_at = fetched_at
                source.last_success_at = fetched_at
                source.last_error = ""
                source.save(update_fields=["last_fetched_at", "last_success_at", "last_error"])
                self.stdout.write(self.style.SUCCESS(f"{fetcher.name}: {len(entries)} entries"))
            except Exception as exc:  # pragma: no cover - best effort logging
                SourceSnapshot.objects.create(
                    source=source,
                    fetched_at=fetched_at,
                    status="error",
                    error_message=str(exc),
                )
                source.last_fetched_at = fetched_at
                source.last_error = str(exc)
                source.save(update_fields=["last_fetched_at", "last_error"])
                self.stdout.write(self.style.ERROR(f"{fetcher.name} failed: {exc}"))
