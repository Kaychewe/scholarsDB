from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.db.models import Count, Max
from django.shortcuts import render
from django.utils import timezone

from .forms import EmailAuthenticationForm, ScholarshipFilterForm
from .models import Scholarship, Source, SourceSnapshot
from .services import sync_scholarships


def landing(request):
    return render(request, "scholarships/landing.html")


def index(request):
    form = ScholarshipFilterForm(request.POST or None)
    fetched_count = 0
    criteria = {}
    form_submitted = False

    if request.method == "POST" and form.is_valid():
        form_submitted = True
        criteria = {
            "country": form.cleaned_data.get("country", "").strip(),
            "level": form.cleaned_data.get("level", "").strip(),
            "field_of_study": form.cleaned_data.get("field_of_study", "").strip(),
        }
        scholarships = list(sync_scholarships(criteria))
        fetched_count = len(scholarships)
    else:
        scholarships = []

    queryset = Scholarship.objects.all()
    if criteria.get("country"):
        queryset = queryset.filter(country__iexact=criteria["country"])
    if criteria.get("level"):
        queryset = queryset.filter(level=criteria["level"])
    if criteria.get("field_of_study"):
        queryset = queryset.filter(field_of_study=criteria["field_of_study"])

    return render(
        request,
        "scholarships/index.html",
        {
            "form": form,
            "scholarships": queryset,
            "fetched_count": fetched_count,
            "form_submitted": form_submitted,
        },
    )


class UserLoginView(LoginView):
    template_name = "registration/login.html"
    authentication_form = EmailAuthenticationForm


@login_required
def telemetry(request):
    now = timezone.now()
    week_ago = now - timedelta(days=7)
    day_ago = now - timedelta(days=1)

    total_scholarships = Scholarship.objects.count()
    recent_scholarships = Scholarship.objects.filter(last_seen_at__gte=week_ago).count()
    active_sources = Source.objects.filter(active=True).count()
    total_sources = Source.objects.count()
    last_success = Source.objects.aggregate(latest=Max("last_success_at"))["latest"]

    total_snapshots = SourceSnapshot.objects.count()
    snapshots_24h = SourceSnapshot.objects.filter(fetched_at__gte=day_ago).count()
    error_snapshots_24h = SourceSnapshot.objects.filter(
        fetched_at__gte=day_ago, status="error"
    ).count()

    by_country = (
        Scholarship.objects.values("country")
        .annotate(count=Count("id"))
        .order_by("-count", "country")[:8]
    )
    by_level = (
        Scholarship.objects.values("level")
        .annotate(count=Count("id"))
        .order_by("-count", "level")
    )
    by_field = (
        Scholarship.objects.values("field_of_study")
        .annotate(count=Count("id"))
        .order_by("-count", "field_of_study")
    )

    sources = Source.objects.order_by("name")

    return render(
        request,
        "scholarships/telemetry.html",
        {
            "total_scholarships": total_scholarships,
            "recent_scholarships": recent_scholarships,
            "active_sources": active_sources,
            "total_sources": total_sources,
            "last_success": last_success,
            "total_snapshots": total_snapshots,
            "snapshots_24h": snapshots_24h,
            "error_snapshots_24h": error_snapshots_24h,
            "by_country": by_country,
            "by_level": by_level,
            "by_field": by_field,
            "sources": sources,
        },
    )
