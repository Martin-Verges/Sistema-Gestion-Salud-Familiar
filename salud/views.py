from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Medicamento
from .forms import MedicamentoForm


@login_required
def listado(request):
    medicamentos = Medicamento.objects.filter(
        integrante__usuario=request.user
    ).select_related("integrante")

    return render(request, "salud/medicamentos_listado.html", {
        "medicamentos": medicamentos,
    })


@login_required
def registrar(request):
    if request.method == "POST":
        form = MedicamentoForm(request.POST, usuario=request.user)

        if form.is_valid():
            medicamento = form.save()
            messages.success(request, "Registro de medicamento guardado correctamente.")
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
    medicamento = get_object_or_404(
        Medicamento,
        pk=pk,
        integrante__usuario=request.user
    )

    if request.method == "POST":
        form = MedicamentoForm(
            request.POST,
            instance=medicamento,
            usuario=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Registro actualizado correctamente.")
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
def eliminar(request, pk):
    medicamento = get_object_or_404(
        Medicamento,
        pk=pk,
        integrante__usuario=request.user
    )

    if request.method == "POST":
        medicamento.delete()
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("medicamentos_listado")

    return render(request, "salud/medicamentos_eliminar.html", {
        "medicamento": medicamento,
    })
