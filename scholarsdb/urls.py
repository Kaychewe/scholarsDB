from django.contrib import admin
from django.urls import include, path

from scholarships import views as scholarship_views

urlpatterns = [
    path("admin/telemetry/", admin.site.admin_view(scholarship_views.telemetry), name="admin-telemetry"),
    path("admin/", admin.site.urls),
    path("", include("scholarships.urls")),
]
