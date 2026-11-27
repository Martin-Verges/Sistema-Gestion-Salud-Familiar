from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import IntegranteFamilia
from .forms import IntegranteFamiliaForm


@login_required
def listado(request):

    integrantes = IntegranteFamilia.objects.filter(
        usuario=request.user
    )

    return render(request, "familia/listado.html", {
        "integrantes": integrantes
    })


@login_required
def registrar(request):

    if request.method == "POST":

        form = IntegranteFamiliaForm(request.POST)

        if form.is_valid():

            integrante = form.save(commit=False)
            integrante.usuario = request.user
            integrante.save()

            messages.success(
                request,
                "Integrante familiar registrado correctamente."
            )

            return redirect("familia_listado")

    else:

        form = IntegranteFamiliaForm()

    return render(request, "familia/formulario.html", {
        "form": form,
        "titulo": "Registrar integrante",
        "boton": "Guardar integrante",
    })


@login_required
def actualizar(request, pk):

    integrante = get_object_or_404(
        IntegranteFamilia,
        pk=pk,
        usuario=request.user
    )

    if request.method == "POST":

        form = IntegranteFamiliaForm(
            request.POST,
            instance=integrante
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Integrante familiar actualizado correctamente."
            )

            return redirect("familia_listado")

    else:

        form = IntegranteFamiliaForm(instance=integrante)

    return render(request, "familia/formulario.html", {
        "form": form,
        "titulo": "Editar integrante",
        "boton": "Actualizar integrante",
    })


@login_required
def eliminar(request, pk):

    integrante = get_object_or_404(
        IntegranteFamilia,
        pk=pk,
        usuario=request.user
    )

    if request.method == "POST":

        integrante.delete()

        messages.success(
            request,
            "Integrante familiar eliminado correctamente."
        )

        return redirect("familia_listado")

    return render(request, "familia/eliminar.html", {
        "integrante": integrante
    })
