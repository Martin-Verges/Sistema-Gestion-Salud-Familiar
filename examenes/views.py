from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

from .models import ExamenMedico
from .forms import ExamenMedicoForm

from core.permissions import (
    obtener_registros_usuario,
    obtener_registro_usuario,
)


@login_required
def listado(request):
    examenes = obtener_registros_usuario(
        ExamenMedico,
        request.user
    ).select_related("integrante")

    return render(
        request,
        "examenes/listado.html",
        {"examenes": examenes}
    )


@login_required
def registrar(request):
    if request.method == "POST":
        formulario = ExamenMedicoForm(
            request.POST,
            usuario=request.user
        )

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Examen médico registrado correctamente."
            )

            return redirect("examenes_listado")

    else:
        formulario = ExamenMedicoForm(usuario=request.user)

    return render(
        request,
        "examenes/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Registrar examen médico",
        }
    )


@login_required
def actualizar(request, pk):
    examen = obtener_registro_usuario(
        ExamenMedico,
        request.user,
        pk
    )

    if request.method == "POST":
        formulario = ExamenMedicoForm(
            request.POST,
            instance=examen,
            usuario=request.user
        )

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Examen médico actualizado correctamente."
            )

            return redirect("examenes_listado")

    else:
        formulario = ExamenMedicoForm(
            instance=examen,
            usuario=request.user
        )

    return render(
        request,
        "examenes/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Editar examen médico",
        }
    )


@login_required
@require_POST
def eliminar(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden(
            "No tienes permisos para eliminar exámenes médicos."
        )

    examen = obtener_registro_usuario(
        ExamenMedico,
        request.user,
        pk
    )

    examen.delete()

    messages.success(
        request,
        "Examen médico eliminado correctamente."
    )

    return redirect("examenes_listado")