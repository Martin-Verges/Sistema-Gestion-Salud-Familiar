from django.contrib import admin
from .models import Medicamento


@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):

    list_display = (
        "nombre",
        "integrante",
        "dosis",
        "frecuencia",
        "fecha_inicio",
        "fecha_termino",
    )

    list_filter = (
        "fecha_inicio",
        "fecha_termino",
    )

    search_fields = (
        "nombre",
        "integrante__nombre",
        "integrante__apellidos",
    )

    ordering = ("nombre",)
