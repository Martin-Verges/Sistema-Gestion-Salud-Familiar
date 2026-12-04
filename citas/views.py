from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

from .models import CitaMedica
from .forms import CitaMedicaForm

from core.permissions import (
    obtener_registros_usuario,
    obtener_registro_usuario,
)


@login_required
def listado(request):
    citas = obtener_registros_usuario(
        CitaMedica,
        request.user
    ).select_related("integrante")

    return render(request, "citas/listado.html", {
        "citas": citas,
    })


@login_required
def registrar(request):
    if request.method == "POST":
        form = CitaMedicaForm(
            request.POST,
            usuario=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Cita médica registrada correctamente."
            )

            return redirect("citas_listado")

    else:
        form = CitaMedicaForm(usuario=request.user)

    return render(request, "citas/formulario.html", {
        "form": form,
        "titulo": "Registrar cita médica",
        "boton": "Guardar cita",
    })


@login_required
def actualizar(request, pk):
    cita = obtener_registro_usuario(
        CitaMedica,
        request.user,
        pk
    )

    if request.method == "POST":
        form = CitaMedicaForm(
            request.POST,
            instance=cita,
            usuario=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Cita médica actualizada correctamente."
            )

            return redirect("citas_listado")

    else:
        form = CitaMedicaForm(
            instance=cita,
            usuario=request.user
        )

    return render(request, "citas/formulario.html", {
        "form": form,
        "titulo": "Editar cita médica",
        "boton": "Actualizar cita",
    })


@login_required
@require_POST
def eliminar(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden(
            "No tienes permisos para eliminar citas médicas."
        )

    cita = obtener_registro_usuario(
        CitaMedica,
        request.user,
        pk
    )

    cita.delete()

    messages.success(
        request,
        "Cita médica eliminada correctamente."
    )

    return redirect("citas_listado")
