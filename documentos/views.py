import os

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404

from .models import DocumentoMedico
from .forms import DocumentoMedicoForm


@login_required
def listado(request):
    documentos = DocumentoMedico.objects.filter(
        integrante__usuario=request.user
    ).select_related("integrante")

    return render(
        request,
        "documentos/listado.html",
        {"documentos": documentos}
    )


@login_required
def registrar(request):
    if request.method == "POST":
        formulario = DocumentoMedicoForm(
            request.POST,
            request.FILES,
            usuario=request.user
        )

        if formulario.is_valid():
            formulario.save()
            messages.success(
                request,
                "Documento médico registrado correctamente."
            )
            return redirect("documentos_listado")
    else:
        formulario = DocumentoMedicoForm(usuario=request.user)

    return render(
        request,
        "documentos/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Registrar documento médico",
        }
    )


@login_required
def actualizar(request, pk):
    documento = get_object_or_404(
        DocumentoMedico,
        pk=pk,
        integrante__usuario=request.user
    )

    if request.method == "POST":
        formulario = DocumentoMedicoForm(
            request.POST,
            request.FILES,
            instance=documento,
            usuario=request.user
        )

        if formulario.is_valid():
            archivo_anterior = documento.archivo
            nombre_anterior = (
                archivo_anterior.name if archivo_anterior else None
            )
            almacenamiento_anterior = (
                archivo_anterior.storage if archivo_anterior else None
            )

            documento_actualizado = formulario.save()
            archivo_nuevo = documento_actualizado.archivo

            nombre_nuevo = (
                archivo_nuevo.name if archivo_nuevo else None
            )

            if (
                nombre_anterior
                and nombre_anterior != nombre_nuevo
            ):
                almacenamiento_anterior.delete(nombre_anterior)

            messages.success(
                request,
                "Documento médico actualizado correctamente."
            )
            return redirect("documentos_listado")
    else:
        formulario = DocumentoMedicoForm(
            instance=documento,
            usuario=request.user
        )

    return render(
        request,
        "documentos/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Editar documento médico",
        }
    )


@login_required
def eliminar(request, pk):
    documento = get_object_or_404(
        DocumentoMedico,
        pk=pk,
        integrante__usuario=request.user
    )

    if request.method == "POST":
        documento.delete()
        messages.success(
            request,
            "Documento médico eliminado correctamente."
        )
        return redirect("documentos_listado")

    return render(
        request,
        "documentos/eliminar.html",
        {"documento": documento}
    )


@login_required
def descargar(request, pk):
    documento = get_object_or_404(
        DocumentoMedico,
        pk=pk,
        integrante__usuario=request.user
    )

    if not documento.archivo:
        raise Http404("El documento no tiene un archivo adjunto.")

    archivo = documento.archivo.open("rb")

    return FileResponse(
        archivo,
        as_attachment=True,
        filename=os.path.basename(documento.archivo.name),
        content_type="application/octet-stream"
    )
