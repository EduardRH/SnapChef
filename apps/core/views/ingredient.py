from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render

from apps.core.forms.ingredient_form import IngredientForm
from apps.core.models import Ingredient
from apps.core.views.home import superuser_or_staff


@user_passes_test(superuser_or_staff)
def ingredient_List(request):
    data = {"title": "Ingredientes", "title1": "Consulta de ingredientes"}
    search_query = request.GET.get("search", "")

    if search_query:
        ingredients_list = Ingredient.objects.filter(
            Q(ingredient_name__icontains=search_query)
            | Q(category__category_name__icontains=search_query)
        ).order_by("id")
    else:
        ingredients_list = Ingredient.objects.all().order_by("id")

    paginator = Paginator(ingredients_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    data["page_obj"] = page_obj
    data["search_query"] = search_query
    return render(request, "pages/admin/ingredient/list_ingredient.html", data)


@user_passes_test(superuser_or_staff)
def ingredient_create(request):
    data = {"title": "ingredientes", "title1": "Añadir Ingredientes"}
    if request.method == "POST":
        form = IngredientForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("ingredient_list")
        else:
            data["form"] = form
            data["error"] = "Error al crear el ingrediente."
            data["url"] = "/ingredient_list"
            return render(request, "pages/admin/form.html", data)
    else:
        form = IngredientForm()
        data["url"] = "/ingredient_list"
        data["form"] = form
    return render(request, "pages/admin/form.html", data)


@user_passes_test(superuser_or_staff)
def ingredient_update(request, id):
    data = {"title": "ingredientes", "title1": "Editar ingredientes"}
    ingredients = Ingredient.objects.get(pk=id)
    if request.method == "POST":
        form = IngredientForm(request.POST, request.FILES, instance=ingredients)
        if form.is_valid():
            form.save()
            return redirect("ingredient_list")
        else:
            data["form"] = form
            data["error"] = "Error al editar el ingrediente."
            data["url"] = "/ingredient_list"
            return render(request, "pages/admin/form.html", data)
    else:
        form = IngredientForm(instance=ingredients)
        data["url"] = "/ingredient_list"
        data["form"] = form
    return render(request, "pages/admin/form.html", data)


@user_passes_test(superuser_or_staff)
def ingredient_delete(request, id):
    ingredientes = Ingredient.objects.get(id=id)
    data = {
        "title": "Eliminar",
        "title1": "Eliminar ingrediente",
        "item": ingredientes,
        "url": "/ingredient_list",
    }
    if request.method == "POST":
        ingredientes.delete()
        return redirect("ingredient_list")
    return render(request, "pages/admin/delete.html", data)
