import json

from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt

from apps.core.views.home import superuser_or_staff
from apps.security.forms.avatar_form import AvatarForm
from apps.security.models import Avatar


@login_required
@csrf_exempt
def update_avatar_user(request):
    if request.method == "POST":
        data = json.loads(request.body)
        avatar_id = data.get("avatar_id")

        try:
            avatar = Avatar.objects.get(id=avatar_id)
            user = request.user
            user.avatar = avatar
            user.save()
            return JsonResponse({"success": True})
        except Avatar.DoesNotExist:
            return JsonResponse(
                {"success": False, "error": "Avatar no encontrado"}, status=400
            )
    return JsonResponse({"success": False, "error": "Método no permitido"}, status=405)


@user_passes_test(superuser_or_staff)
def avatar_List(request):
    data = {"title": "Avatars", "title1": "Consulta de avatars"}
    avatars_list = Avatar.objects.all().order_by("id")
    paginator = Paginator(avatars_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    data["page_obj"] = page_obj
    return render(request, "pages/admin/avatar/list_avatar.html", data)


@user_passes_test(superuser_or_staff)
def avatar_create(request):
    data = {"title": "avatars", "title1": "Añadir avatars"}
    if request.method == "POST":
        form = AvatarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("avatar_list")
        else:
            data["form"] = form
            data["error"] = "Error al crear el avatar."
            data["url"] = "/avatar_list"
            return render(request, "page/admin/form.html", data)
    else:
        form = AvatarForm()
        data["url"] = "/avatar_list"
        data["form"] = form
    return render(request, "pages/admin/form.html", data)


@user_passes_test(superuser_or_staff)
def avatar_update(request, id):
    data = {"title": "avatars", "title1": "Editar avatars"}
    avatars = Avatar.objects.get(pk=id)
    if request.method == "POST":
        form = AvatarForm(request.POST, request.FILES, instance=avatars)
        if form.is_valid():
            form.save()
            return redirect("avatar_list")
        else:
            data["form"] = form
            data["error"] = "Error al editar el avatar."
            data["url"] = "/avatar_list"
            return render(request, "pages/admin/form.html", data)
    else:
        form = AvatarForm(instance=avatars)
        data["form"] = form
        data["url"] = "/avatar_list"
    return render(request, "pages/admin/form.html", data)


@user_passes_test(superuser_or_staff)
def avatar_delete(request, id):
    avatars = Avatar.objects.get(id=id)
    data = {
        "title": "Eliminar",
        "title1": "Eliminar avatar",
        "item": avatars,
        "url": "/avatar_list",
    }
    if request.method == "POST":
        avatars.delete()
        return redirect("avatar_list")
    return render(request, "pages/admin/delete.html", data)
