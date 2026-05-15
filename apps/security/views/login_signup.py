from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout as auth_logout
from django.shortcuts import redirect, render

from apps.security.forms.login_form import LoginForm
from apps.security.forms.signup_form import SignUpForm


def signup(request):
    if request.method == "GET":
        form = SignUpForm()
        return render(request, "pages/security/auth/signup.html", {"form": form})

    elif request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")

    return render(request, "pages/security/auth/signup.html", {"form": form})


def Customlogin(request):
    if request.method == "GET":
        form = LoginForm()
        return render(request, "pages/security/auth/login.html", {"form": form})

    elif request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("email")
            password = form.cleaned_data.get("password")
            user = authenticate(request, email=email, password=password)
            if user is not None:
                login(request, user)
                return redirect("home")
            else:
                messages.error(request, "Usuario o contraseña inválidos")

        return render(request, "pages/security/auth/login.html", {"form": form})


def logout(request):
    auth_logout(request)
    return redirect("home")
