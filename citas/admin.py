from django.contrib import admin
from .models import CitaMedica


@admin.register(CitaMedica)
class CitaMedicaAdmin(admin.ModelAdmin):

    list_display = (
        "motivo",
        "integrante",
        "establecimiento",
        "profesional",
        "fecha",
        "hora",
        "estado",
    )

    list_filter = (
        "estado",
        "fecha",
        "establecimiento",
    )

    search_fields = (
        "motivo",
        "integrante__nombre",
        "integrante__apellidos",
        "establecimiento",
        "profesional",
    )

    ordering = ("fecha", "hora")
