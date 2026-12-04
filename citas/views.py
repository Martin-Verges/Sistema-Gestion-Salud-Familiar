from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import CitaMedica
from .forms import CitaMedicaForm


@login_required
def listado(request):
    citas = CitaMedica.objects.filter(
        integrante__usuario=request.user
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
            cita = form.save()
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
    cita = get_object_or_404(
        CitaMedica,
        pk=pk,
        integrante__usuario=request.user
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
def eliminar(request, pk):
    cita = get_object_or_404(
        CitaMedica,
        pk=pk,
        integrante__usuario=request.user
    )

    if request.method == "POST":
        cita.delete()
        messages.success(
            request,
            "Cita médica eliminada correctamente."
        )
        return redirect("citas_listado")

    return render(request, "citas/eliminar.html", {
        "cita": cita,
    })
