from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from apps.core.views.home import home
from apps.security.views import avatar, login_signup, profile, reset_password, user

urlpatterns = [
    path("", home, name="home"),
    path("login/", login_signup.Customlogin, name="login"),
    path("signup/", login_signup.signup, name="signup"),
    path("logout/", login_signup.logout, name="logout"),
    path("user_profile/", profile.user_profile, name="user_profile"),
    path("user_list/", user.user_List, name="user_list"),
    path("user_delete/<int:id>/", user.user_delete, name="user_delete"),
    path("admin_dashboard/", user.admin_dashboard, name="admin_dashboard"),
    path("avatar_list/", avatar.avatar_List, name="avatar_list"),
    path("avatar_create/", avatar.avatar_create, name="avatar_create"),
    path("avatar_update/<int:id>/", avatar.avatar_update, name="avatar_update"),
    path("avatar_delete/<int:id>/", avatar.avatar_delete, name="avatar_delete"),
    path("update_avatar_user/", avatar.update_avatar_user, name="update_avatar_user"),
    path(
        "solicitar-cambio/",
        reset_password.password_reset_request_view,
        name="password_reset_request",
    ),
    path("verificar-codigo/", reset_password.verify_code_view, name="verify_code"),
    path(
        "cambiar-contraseña/", reset_password.reset_password_view, name="reset_password"
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
