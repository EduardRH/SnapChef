from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import redirect, render

from apps.core.views.home import superuser_or_staff
from apps.security.models import CustomUser


@user_passes_test(superuser_or_staff)
def admin_dashboard(request):
    return render(
        request, "pages/admin/dashboard/dashboard.html", {"user": request.user}
    )


@user_passes_test(superuser_or_staff)
def user_List(request):
    data = {"title": "usuarios", "title1": "Consulta de usuarios"}
    users_list = CustomUser.objects.all().order_by("id")
    paginator = Paginator(users_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    data["page_obj"] = page_obj
    return render(request, "pages/admin/user/list_user.html", data)


@user_passes_test(superuser_or_staff)
def user_delete(request, id):
    users = CustomUser.objects.get(id=id)
    data = {"title": "Eliminar", "title1": "Eliminar usuario", "user": users}
    if request.method == "POST":
        CustomUser.delete()
        return redirect("user_list")
    return render(request, "pages/admin/user/delete.html", data)
