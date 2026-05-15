import requests
from decouple import config
from django import forms
from django.contrib.auth.password_validation import (
    get_default_password_validators,
    validate_password,
)
from django.core.exceptions import ValidationError

from apps.security.models import CustomUser

api_key = config("HUNTER_API_KEY")


def get_password_help_text():
    validators = get_default_password_validators()
    help_texts = [
        validator.get_help_text()
        for validator in validators
        if hasattr(validator, "get_help_text")
    ]
    return " ".join(help_texts)


class SignUpForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Contraseña",
        help_text=get_password_help_text(),
    )

    class Meta:
        model = CustomUser
        fields = ["email", "password"]

    def clean_password(self):
        password = self.cleaned_data.get("password")
        try:
            validate_password(password)
        except ValidationError as e:
            raise forms.ValidationError(
                "La contraseña no es segura: " + " ".join(e.messages)
            )
        return password

    def clean_email(self):
        email = self.cleaned_data.get("email")

        try:
            response = requests.get(
                f"https://api.hunter.io/v2/email-verifier?email={email}&api_key={api_key}"
            )
            response.raise_for_status()
        except requests.RequestException as e:
            raise ValidationError(f"Error al verificar el correo: {e}")

        result = response.json()

        if "data" not in result or result["data"].get("status") != "valid":
            raise ValidationError(
                "El correo electrónico no es válido o no pudo verificarse."
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class SetNewPasswordForm(forms.Form):
    new_password = forms.CharField(
        widget=forms.PasswordInput,
        help_text=get_password_help_text(),
    )
