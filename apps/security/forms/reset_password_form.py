import re

from django import forms


class PasswordResetRequestForm(forms.Form):
    email = forms.EmailField(label="Correo electrónico", max_length=254)


class CodeVerificationForm(forms.Form):
    code = forms.CharField(label="Código de verificación", max_length=6)


class SetNewPasswordForm(forms.Form):
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Nueva contraseña"}),
        label="Nueva contraseña",
        error_messages={"required": "Este campo es obligatorio."},
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Confirmar nueva contraseña"}),
        label="Confirmar nueva contraseña",
        error_messages={"required": "Este campo es obligatorio."},
    )

    def clean_new_password(self):
        new_password = self.cleaned_data.get("new_password")

        if len(new_password) < 8:
            raise forms.ValidationError(
                "La contraseña debe tener al menos 8 caracteres."
            )

        if not re.search(r"\d", new_password):
            raise forms.ValidationError(
                "La contraseña debe contener al menos un número."
            )

        if not re.search(r"[A-Za-z]", new_password):
            raise forms.ValidationError(
                "La contraseña debe contener al menos una letra."
            )

        return new_password

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get("new_password")
        confirm_password = cleaned_data.get("confirm_password")

        if new_password and confirm_password and new_password != confirm_password:
            raise forms.ValidationError("Las contraseñas no coinciden.")

        return cleaned_data
