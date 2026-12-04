from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

from .models import IntegranteFamilia
from .forms import IntegranteFamiliaForm

from core.permissions import (
    obtener_registros_usuario,
    obtener_registro_usuario,
)


@login_required
def listado(request):
    integrantes = obtener_registros_usuario(
        IntegranteFamilia,
        request.user,
        relacion="usuario"
    )

    return render(request, "familia/listado.html", {
        "integrantes": integrantes
    })


@login_required
def registrar(request):
    if request.method == "POST":
        form = IntegranteFamiliaForm(
            request.POST,
            usuario_actual=request.user
        )

        if form.is_valid():
            integrante = form.save(commit=False)

            if request.user.is_superuser:
                integrante.usuario = form.cleaned_data["usuario"]
            else:
                integrante.usuario = request.user

            integrante.save()

            messages.success(
                request,
                "Integrante familiar registrado correctamente."
            )

            return redirect("familia_listado")

    else:
        form = IntegranteFamiliaForm(
            usuario_actual=request.user
        )

    return render(request, "familia/formulario.html", {
        "form": form,
        "titulo": "Registrar integrante",
        "boton": "Guardar integrante",
    })


@login_required
def actualizar(request, pk):
    integrante = obtener_registro_usuario(
        IntegranteFamilia,
        request.user,
        pk,
        relacion="usuario"
    )

    if request.method == "POST":
        form = IntegranteFamiliaForm(
            request.POST,
            instance=integrante,
            usuario_actual=request.user
        )

        if form.is_valid():
            integrante_actualizado = form.save(commit=False)

            if request.user.is_superuser:
                integrante_actualizado.usuario = (
                    form.cleaned_data["usuario"]
                )

            integrante_actualizado.save()

            messages.success(
                request,
                "Integrante familiar actualizado correctamente."
            )

            return redirect("familia_listado")

    else:
        form = IntegranteFamiliaForm(
            instance=integrante,
            usuario_actual=request.user
        )

    return render(request, "familia/formulario.html", {
        "form": form,
        "titulo": "Editar integrante",
        "boton": "Actualizar integrante",
    })


@login_required
@require_POST
def eliminar(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden(
            "No tienes permisos para eliminar integrantes familiares."
        )

    integrante = obtener_registro_usuario(
        IntegranteFamilia,
        request.user,
        pk,
        relacion="usuario"
    )

    integrante.delete()

    messages.success(
        request,
        "Integrante familiar eliminado correctamente."
    )

    return redirect("familia_listado")