from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm

from .models import FIELD_CHOICES, LEVEL_CHOICES


class ScholarshipFilterForm(forms.Form):
    country = forms.CharField(required=False, max_length=120)
    level = forms.ChoiceField(
        required=False,
        choices=[("", "Any level")] + LEVEL_CHOICES,
    )
    field_of_study = forms.ChoiceField(
        required=False,
        choices=[("", "Any field")] + FIELD_CHOICES,
    )


class EmailAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label="Username or email")

    def clean(self):
        username = self.cleaned_data.get("username")
        if username and "@" in username:
            User = get_user_model()
            try:
                user = User.objects.get(email__iexact=username)
                self.cleaned_data["username"] = user.get_username()
            except User.DoesNotExist:
                pass
        return super().clean()
