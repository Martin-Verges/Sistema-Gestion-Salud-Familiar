from django.contrib import admin
from .models import DocumentoMedico


@admin.register(DocumentoMedico)
class DocumentoMedicoAdmin(admin.ModelAdmin):

    list_display = (
        "nombre",
        "tipo",
        "integrante",
        "fecha_documento",
        "fecha_registro",
    )

    list_filter = (
        "tipo",
        "fecha_documento",
    )

    search_fields = (
        "nombre",
        "descripcion",
        "integrante__nombre",
        "integrante__apellidos",
    )

    ordering = (
        "-fecha_documento",
    )
