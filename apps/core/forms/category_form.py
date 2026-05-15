from django.forms import ModelForm

from apps.core.models import Category


class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ["category_name", "state"]
        labels = {"category_name": "nombre categoria", "state": "estado"}
