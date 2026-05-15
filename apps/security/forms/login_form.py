from django import forms
from django.contrib.auth import authenticate


class LoginForm(forms.Form):
    email = forms.EmailField(label="correo electronico")
    password = forms.CharField(label="contraseña")

    def clean(self):
        clean_data = super().clean()
        email = clean_data.get("email")
        password = clean_data.get("password")
        if email and password:
            user = authenticate(email=email, password=password)
            if user is None:
                raise forms.ValidationError(
                    "El correo electronico o la contraseña no son correctos."
                )
        return clean_data
