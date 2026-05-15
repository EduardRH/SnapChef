from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import redirect, render

from apps.core.forms.category_form import CategoryForm
from apps.core.models import Category
from apps.core.views.home import superuser_or_staff


@user_passes_test(superuser_or_staff)
def category_List(request):
    data = {"title": "Categorias", "title1": "Consulta de categorias"}
    search_query = request.GET.get("search", "")
    if search_query:
        categorys_list = Category.objects.filter(
            category_name__icontains=search_query
        ).order_by("id")
    else:
        categorys_list = Category.objects.all().order_by("id")

    paginator = Paginator(categorys_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    data["page_obj"] = page_obj
    data["search_query"] = search_query
    return render(request, "pages/admin/category/list_category.html", data)


@user_passes_test(superuser_or_staff)
def category_create(request):
    data = {"title": "Categorias", "title1": "Añadir Categorias"}
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("category_list")
        else:
            data["form"] = form
            data["error"] = "Error al crear la categoria."
            data["url"] = "/category_list"
            return render(request, "pages/admin/form.html", data)
    else:
        form = CategoryForm()
        data["form"] = form
        data["url"] = "/category_list"
    return render(request, "pages/admin/form.html", data)


@user_passes_test(superuser_or_staff)
def category_update(request, id):
    data = {"title": "Categorias", "title1": "Editar categorias"}
    categorias = Category.objects.get(pk=id)
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=categorias)
        if form.is_valid():
            form.save()
            return redirect("category_list")
        else:
            data["form"] = form
            data["error"] = "Error al editar la categoria."
            data["url"] = "/category_list"
            return render(request, "pages/admin/form.html", data)
    else:
        form = CategoryForm(instance=categorias)
        data["form"] = form
        data["url"] = "/category_list"
    return render(request, "pages/admin/form.html", data)


@user_passes_test(superuser_or_staff)
def category_delete(request, id):
    categorias = Category.objects.get(id=id)
    data = {
        "title": "Eliminar",
        "title1": "Eliminar Categoria",
        "item": categorias,
        "url": "/category_list",
    }
    if request.method == "POST":
        categorias.delete()
        return redirect("category_list")
    return render(request, "pages/admin/delete.html", data)
