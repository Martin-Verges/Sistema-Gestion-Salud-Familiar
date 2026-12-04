from django.contrib import admin
from .models import ExamenMedico


@admin.register(ExamenMedico)
class ExamenMedicoAdmin(admin.ModelAdmin):

    list_display = (
        "nombre",
        "tipo",
        "integrante",
        "establecimiento",
        "fecha_solicitud",
        "fecha_realizacion",
        "estado",
    )

    list_filter = (
        "estado",
        "tipo",
        "fecha_solicitud",
    )

    search_fields = (
        "nombre",
        "tipo",
        "integrante__nombre",
        "integrante__apellidos",
        "establecimiento",
        "profesional",
    )

    ordering = ("-fecha_solicitud",)
