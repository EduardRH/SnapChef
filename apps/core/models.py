from django.db import models
from django.utils import timezone

from apps.security.models import CustomUser


class Category(models.Model):
    category_name = models.CharField(
        verbose_name="Nombre de categoria", max_length=30, unique=True
    )
    state = models.BooleanField(default=True, verbose_name="Estado")

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.category_name


class Ingredient(models.Model):
    ingredient_name = models.CharField(
        verbose_name="Nombre del ingrediente", max_length=30, unique=True
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="Categoria",
        verbose_name="Categoria",
    )
    image = models.ImageField(verbose_name="Imagen", upload_to="ingredients/")

    state = models.BooleanField(default=True, verbose_name="Estado")

    id_class = models.IntegerField(verbose_name="ID de clase", null=False, blank=False)

    class Meta:
        verbose_name = "Ingrediente"
        verbose_name_plural = "Ingredientes"

    def __str__(self):
        return self.ingredient_name


class FavoriteRecipe(models.Model):

    recipe_name = models.CharField(
        verbose_name="Nombre de receta", max_length=250, unique=False
    )
    image = models.ImageField(
        verbose_name="Imagen",
        upload_to="favrecipe/",
    )
    recipe_type = models.CharField(
        verbose_name="Tipo de receta",
        max_length=25,
    )
    ingredients = models.CharField(verbose_name="Ingredientes", max_length=10000)

    preparation = models.CharField(verbose_name="Preparación", max_length=10000)

    user = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name="CustomUser"
    )

    state = models.BooleanField(default=True, verbose_name="Estado")

    created_at = models.DateTimeField(
        verbose_name="Fecha de creación", default=timezone.now
    )

    class Meta:
        verbose_name = "Receta favorita"
        verbose_name_plural = "Recetas favoritas"

    def __str__(self):
        return self.recipe_name
