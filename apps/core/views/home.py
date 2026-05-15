from django.shortcuts import render


def superuser_or_staff(user):
    return user.is_superuser or user.is_staff


def home(request):
    return render(request, "pages/home/index.html")
