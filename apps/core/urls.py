from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from .views import category, detection, favorite_recipe, home, ingredient, recipe

urlpatterns = [
    path("", home.home, name="home"),
    path(
        "favorite_recipes/", favorite_recipe.favorite_recipes, name="favorite_recipes"
    ),
    path(
        "delete_favorite_recipe/<int:recipe_id>/",
        favorite_recipe.delete_favorite_recipe,
        name="delete_favorite_recipe",
    ),
    path(
        "save-favorite-recipe/",
        favorite_recipe.save_favorite_recipe,
        name="save_favorite_recipe",
    ),
    path("favrecipe_list/", favorite_recipe.favrecipe_List, name="favrecipe_list"),
    path("ingredient_list/", ingredient.ingredient_List, name="ingredient_list"),
    path("ingredient_create/", ingredient.ingredient_create, name="ingredient_create"),
    path(
        "ingredient_update/<int:id>/",
        ingredient.ingredient_update,
        name="ingredient_update",
    ),
    path(
        "ingredient_delete/<int:id>/",
        ingredient.ingredient_delete,
        name="ingredient_delete",
    ),
    path("category_list/", category.category_List, name="category_list"),
    path("category_create/", category.category_create, name="category_create"),
    path("category_update/<int:id>/", category.category_update, name="category_update"),
    path("category_delete/<int:id>/", category.category_delete, name="category_delete"),
    path("object_detect/", detection.upload_image, name="object_detect"),
    path("generate_recipe/", recipe.generate_recipe, name="generate_recipe"),
    path("names_recipe/", recipe.names_recipe, name="names_recipe"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
