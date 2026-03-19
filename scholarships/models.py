from django.db import models
from django.utils import timezone

LEVEL_CHOICES = [
    ("undergraduate", "Undergraduate"),
    ("masters", "Masters"),
    ("phd", "PhD"),
    ("postdoc", "Postdoc"),
]

FIELD_CHOICES = [
    ("stem", "STEM"),
    ("business", "Business"),
    ("arts", "Arts & Humanities"),
    ("health", "Health & Medicine"),
]


class Scholarship(models.Model):
    external_id = models.CharField(max_length=120, unique=True)
    source = models.ForeignKey(
        "Source",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="scholarships",
    )
    title = models.CharField(max_length=255)
    provider = models.CharField(max_length=255)
    country = models.CharField(max_length=120)
    level = models.CharField(max_length=40, choices=LEVEL_CHOICES)
    field_of_study = models.CharField(max_length=40, choices=FIELD_CHOICES)
    amount = models.CharField(max_length=120, blank=True)
    deadline = models.DateField(null=True, blank=True)
    url = models.URLField(max_length=500, blank=True)
    description = models.TextField(blank=True)
    last_seen_at = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["deadline", "title"]

    def __str__(self) -> str:
        return f"{self.title} ({self.provider})"


class Source(models.Model):
    SOURCE_TYPE_CHOICES = [
        ("json_url", "JSON URL"),
        ("rss", "RSS feed"),
        ("api", "API"),
        ("local_file", "Local file"),
    ]

    FETCH_FREQUENCY_CHOICES = [
        ("adhoc", "Ad hoc"),
        ("daily", "Daily"),
        ("weekly", "Weekly"),
        ("monthly", "Monthly"),
    ]

    name = models.CharField(max_length=200, unique=True)
    source_type = models.CharField(max_length=40, choices=SOURCE_TYPE_CHOICES)
    location = models.CharField(max_length=500)
    parser_name = models.CharField(max_length=120, default="json_list_v1")
    field_map = models.JSONField(default=dict, blank=True)
    fetch_frequency = models.CharField(
        max_length=40, choices=FETCH_FREQUENCY_CHOICES, default="adhoc"
    )
    trust_level = models.PositiveSmallIntegerField(default=3)
    active = models.BooleanField(default=True)
    last_fetched_at = models.DateTimeField(null=True, blank=True)
    last_success_at = models.DateTimeField(null=True, blank=True)
    last_error = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class SourceSnapshot(models.Model):
    STATUS_CHOICES = [
        ("success", "Success"),
        ("error", "Error"),
    ]

    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name="snapshots")
    fetched_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    content_type = models.CharField(max_length=120, blank=True)
    raw_body = models.TextField(blank=True)
    error_message = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"{self.source.name} @ {self.fetched_at:%Y-%m-%d %H:%M}"
