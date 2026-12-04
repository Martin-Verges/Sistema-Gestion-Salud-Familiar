from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

from .models import Medicamento
from .forms import MedicamentoForm

from core.permissions import (
    obtener_registros_usuario,
    obtener_registro_usuario,
)


@login_required
def listado(request):
    medicamentos = obtener_registros_usuario(
        Medicamento,
        request.user
    ).select_related("integrante")

    return render(request, "salud/medicamentos_listado.html", {
        "medicamentos": medicamentos,
    })


@login_required
def registrar(request):
    if request.method == "POST":
        form = MedicamentoForm(
            request.POST,
            usuario=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Registro de medicamento guardado correctamente."
            )

            return redirect("medicamentos_listado")

    else:
        form = MedicamentoForm(usuario=request.user)

    return render(request, "salud/medicamentos_formulario.html", {
        "form": form,
        "titulo": "Registrar medicamento",
        "boton": "Guardar registro",
    })


@login_required
def actualizar(request, pk):
    medicamento = obtener_registro_usuario(
        Medicamento,
        request.user,
        pk
    )

    if request.method == "POST":
        form = MedicamentoForm(
            request.POST,
            instance=medicamento,
            usuario=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Registro actualizado correctamente."
            )

            return redirect("medicamentos_listado")

    else:
        form = MedicamentoForm(
            instance=medicamento,
            usuario=request.user
        )

    return render(request, "salud/medicamentos_formulario.html", {
        "form": form,
        "titulo": "Editar registro",
        "boton": "Actualizar registro",
    })


@login_required
@require_POST
def eliminar(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden(
            "No tienes permisos para eliminar medicamentos."
        )

    medicamento = obtener_registro_usuario(
        Medicamento,
        request.user,
        pk
    )

    medicamento.delete()

    messages.success(
        request,
        "Registro eliminado correctamente."
    )

    return redirect("medicamentos_listado")