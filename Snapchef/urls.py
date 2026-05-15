from django.contrib import admin
from django.urls import include, path

from apps.security.views.login_signup import login

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("", include("apps.security.urls")),
    path("login/", login, name="login"),
]
