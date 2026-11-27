from django.contrib import admin
from .models import IntegranteFamilia


@admin.register(IntegranteFamilia)
class IntegranteFamiliaAdmin(admin.ModelAdmin):

    list_display = (
        "nombre",
        "apellidos",
        "parentesco",
        "usuario",
        "fecha_registro",
    )

    list_filter = (
        "parentesco",
        "fecha_registro",
    )

    search_fields = (
        "nombre",
        "apellidos",
        "usuario__username",
        "usuario__email",
    )

    ordering = (
        "nombre",
        "apellidos",
    )
