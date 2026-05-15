from django.forms import ModelChoiceField, ModelForm

from apps.core.models import Category, Ingredient


class IngredientForm(ModelForm):
    category = ModelChoiceField(queryset=Category.objects.filter(state=True))

    class Meta:
        model = Ingredient
        fields = ["ingredient_name", "category", "image", "state", "id_class"]
        labels = {
            "ingredient_name": "nombre de ingrediente",
            "state": "estado",
            "image": "imagen",
            "category": "Categoria",
            "id_class": "ID de clase",
        }
