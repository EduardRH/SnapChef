import base64

import requests
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.core.paginator import Paginator
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt

from apps.core.models import FavoriteRecipe
from apps.core.views.home import superuser_or_staff


@login_required
def favorite_recipes(request):
    recipes = FavoriteRecipe.objects.filter(user=request.user)
    for recipe in recipes:
        recipe.steps = recipe.preparation.split("\\n")
    return render(
        request, "pages/favorite_recipes/favrecipes.html", {"recipes": recipes}
    )


@user_passes_test(superuser_or_staff)
def favrecipe_List(request):
    data = {"title": "Recetas favoritas", "title1": "Consulta de recetas favoritas"}
    favrecipes_list = FavoriteRecipe.objects.all().order_by("id")
    paginator = Paginator(favrecipes_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    data["page_obj"] = page_obj
    return render(request, "pages/admin/fav_recipes/list_fav_recipes.html", data)


@login_required
def delete_favorite_recipe(request, recipe_id):
    if request.method == "POST":
        recipe = get_object_or_404(FavoriteRecipe, id=recipe_id, user=request.user)
        recipe.delete()
        return redirect("favorite_recipes")
    return HttpResponse(status=405)


@login_required
@csrf_exempt
def save_favorite_recipe(request):
    if request.method == "POST":
        name_recipe = request.POST.get("name_recipe", "")
        recipe = request.POST.get("recipe", "")
        meal_type = request.POST.get("meal_type", "")
        ingredients = request.POST.get("ingredients", "")
        image = request.POST.get("image_url", "")

        if not image.startswith(("http://", "https://")):
            image = request.build_absolute_uri(image)

        response = requests.get(image)
        if response.status_code == 200:
            image_name = f"favrecipe/{name_recipe}.jpg"
            image_content = ContentFile(response.content)
            image_path = default_storage.save(image_name, image_content)

            favorite_recipe = FavoriteRecipe(
                recipe_name=name_recipe,
                image=image_path,
                recipe_type=meal_type,
                ingredients=ingredients,
                preparation=recipe,
                user=request.user,
                state=True,
            )
            favorite_recipe.save()
            return redirect("favorite_recipes")
    return JsonResponse({"status": "error"}, status=400)
