from django import forms

from apps.security.models import Avatar


class AvatarForm(forms.ModelForm):
    class Meta:
        model = Avatar
        fields = ["avatar_name", "image", "state"]
        labels = {
            "avatar_name": "Nombre de avatar",
            "image": "Imagen",
            "state": "Estado",
        }
