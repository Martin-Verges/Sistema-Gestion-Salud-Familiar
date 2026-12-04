from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import ExamenMedico
from .forms import ExamenMedicoForm


@login_required
def listado(request):
    examenes = ExamenMedico.objects.filter(
        integrante__usuario=request.user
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
            examen = formulario.save()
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
    examen = get_object_or_404(
        ExamenMedico,
        pk=pk,
        integrante__usuario=request.user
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
def eliminar(request, pk):
    examen = get_object_or_404(
        ExamenMedico,
        pk=pk,
        integrante__usuario=request.user
    )

    if request.method == "POST":
        examen.delete()
        messages.success(
            request,
            "Examen médico eliminado correctamente."
        )
        return redirect("examenes_listado")

    return render(
        request,
        "examenes/eliminar.html",
        {"examen": examen}
    )
