from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.http import require_POST
from django.contrib import messages

from .forms import RegistroForm


def registro(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegistroForm(request.POST)

        if form.is_valid():
            usuario = form.save()

            # Los registros públicos nunca crean administradores.
            usuario.is_superuser = False
            usuario.is_staff = False
            usuario.save()

            messages.success(
                request,
                "Tu cuenta ha sido creada correctamente. "
                "Ya puedes iniciar sesión."
            )

            return redirect("login")

    else:
        form = RegistroForm()

    return render(request, "usuarios/registro.html", {
        "form": form
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            usuario = form.get_user()

            login(request, usuario)

            messages.success(
                request,
                "Has iniciado sesión correctamente."
            )

            return redirect("dashboard")

    else:
        form = AuthenticationForm()

    return render(request, "usuarios/login.html", {
        "form": form
    })


@login_required
def dashboard(request):
    return render(request, "dashboard.html")


@login_required
@require_POST
def logout_view(request):
    logout(request)

    messages.success(
        request,
        "Has cerrado sesión correctamente."
    )

    return redirect("login")
