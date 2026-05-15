from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.core.models import FavoriteRecipe
from apps.security.models import Avatar


@login_required
def user_profile(request):
    user = request.user
    recipes = FavoriteRecipe.objects.filter(user=request.user)[:5]
    avatars = Avatar.objects.filter(state=True)
    return render(
        request,
        "pages/security/profile/user_profile.html",
        {"user": user, "avatars": avatars, "recipes": recipes},
    )
