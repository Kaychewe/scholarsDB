from django.contrib import admin

from .models import Scholarship, Source, SourceSnapshot


@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ("title", "provider", "country", "level", "field_of_study", "deadline")
    list_filter = ("country", "level", "field_of_study")
    search_fields = ("title", "provider")


@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ("name", "source_type", "location", "active", "fetch_frequency", "last_success_at")
    list_filter = ("source_type", "active", "fetch_frequency")
    search_fields = ("name", "location")


@admin.register(SourceSnapshot)
class SourceSnapshotAdmin(admin.ModelAdmin):
    list_display = ("source", "status", "fetched_at")
    list_filter = ("status", "source")
    search_fields = ("source__name",)
