from django.contrib import admin

from apps.core.models import Category, FavoriteRecipe, Ingredient

admin.site.register(Category)
admin.site.register(Ingredient)
admin.site.register(FavoriteRecipe)
