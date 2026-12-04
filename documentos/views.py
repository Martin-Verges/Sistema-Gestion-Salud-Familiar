import os

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import (
    FileResponse,
    Http404,
    HttpResponseForbidden,
)
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from .models import DocumentoMedico
from .forms import DocumentoMedicoForm

from core.permissions import (
    obtener_registros_usuario,
    obtener_registro_usuario,
)


@login_required
def listado(request):
    documentos = obtener_registros_usuario(
        DocumentoMedico,
        request.user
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
    documento = obtener_registro_usuario(
        DocumentoMedico,
        request.user,
        pk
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
@require_POST
def eliminar(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden(
            "No tienes permisos para eliminar documentos médicos."
        )

    documento = obtener_registro_usuario(
        DocumentoMedico,
        request.user,
        pk
    )

    documento.delete()

    messages.success(
        request,
        "Documento médico eliminado correctamente."
    )

    return redirect("documentos_listado")


@login_required
def descargar(request, pk):
    documento = obtener_registro_usuario(
        DocumentoMedico,
        request.user,
        pk
    )

    if not documento.archivo:
        raise Http404(
            "El documento no tiene un archivo adjunto."
        )

    try:
        archivo = documento.archivo.open("rb")
    except (FileNotFoundError, OSError):
        raise Http404(
            "El archivo solicitado no está disponible."
        )

    return FileResponse(
        archivo,
        as_attachment=True,
        filename=os.path.basename(documento.archivo.name),
        content_type="application/octet-stream"
    )