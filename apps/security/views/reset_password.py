import random

from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from apps.security.forms.reset_password_form import (
    CodeVerificationForm,
    PasswordResetRequestForm,
    SetNewPasswordForm,
)
from apps.security.models import CustomUser


def generate_verification_code():
    return random.randint(1000, 9999)


def password_reset_request_view(request):
    if request.method == "POST":
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            try:
                user = CustomUser.objects.get(email=email)
                verification_code = generate_verification_code()

                request.session["verification_code"] = verification_code
                request.session["user_id"] = user.id

                html_message = f"""
                <html>
                    <head>
                        <style>
                            body {{ font-family: 'Arial', sans-serif; line-height: 1.6; color: #000000; }}
                            .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                            .header {{ background-color: #000000; padding: 20px; text-align: center; color: white; }}
                            .content {{ background-color: #f9f9f9; padding: 20px; border-radius: 5px; }}
                            .verification-code {{ font-size: 32px; font-weight: bold; color: #000000; text-align: center; margin: 20px 0; }}
                            .footer {{ text-align: center; margin-top: 20px; font-size: 12px; color: #000000; }}
                        </style>
                    </head>
                    <body>
                        <div class="container">
                            <div class="header">
                                <h1>SnapChef</h1>
                            </div>
                            <div class="content">
                                <h2>Código de Verificación</h2>
                                <p>Hola,</p>
                                <p>Has solicitado cambiar tu contraseña. Por favor, utiliza el siguiente <strong>código de verificación</strong>:</p>
                                <div class="verification-code">{verification_code}</div>
                                <p>Si no has solicitado este cambio, por favor ignora este correo o contacta con nuestro equipo de soporte.</p>
                            </div>
                            <div class="footer">
                                <p>&copy; 2024 SnapChef. Todos los derechos reservados.</p>
                                <p><a href="https://snapchef.com" style="color: #4CAF50;">www.snap_chef.com</a></p>
                            </div>
                        </div>
                    </body>
                </html>
                """

                send_mail(
                    subject="Código de Verificación - SnapChef",
                    message="",
                    from_email="no-reply@snapchef.com",
                    recipient_list=[email],
                    fail_silently=False,
                    html_message=html_message,
                )

                messages.success(
                    request, "El código ha sido enviado a tu correo electrónico."
                )
                return redirect("verify_code")
            except CustomUser.DoesNotExist:
                messages.error(
                    request, "No existe un usuario con ese correo electrónico."
                )
    else:
        form = PasswordResetRequestForm()

    storage = messages.get_messages(request)
    for _ in storage:
        pass
    return render(
        request,
        "pages/security/reset_password/password_reset_request.html",
        {"form": form},
    )


def verify_code_view(request):
    if request.method == "POST":
        form = CodeVerificationForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data["code"]
            verification_code = request.session.get("verification_code")
            if verification_code and str(verification_code) == code:
                return redirect("reset_password")
            else:
                messages.error(request, "Código de verificación incorrecto.")
    else:
        form = CodeVerificationForm()

    storage = messages.get_messages(request)
    for _ in storage:
        pass

    return render(
        request, "pages/security/reset_password/verify_code.html", {"form": form}
    )


def reset_password_view(request):
    user_id = request.session.get("user_id")

    if not user_id:
        messages.error(request, "La sesión ha expirado o no tienes acceso.")
        return redirect("password_reset_request")

    user = get_object_or_404(CustomUser, id=user_id)

    if request.method == "POST":
        form = SetNewPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data["new_password"]
            user.password = make_password(new_password)
            user.save()

            messages.success(request, "Tu contraseña ha sido cambiada con éxito.")
            return redirect("login")
        else:
            messages.error(request, "Por favor, corrige los errores en el formulario.")
    else:
        form = SetNewPasswordForm()

    storage = messages.get_messages(request)
    for _ in storage:
        pass

    return render(
        request, "pages/security/reset_password/reset_password.html", {"form": form}
    )
