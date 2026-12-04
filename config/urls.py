from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.decorators import user_passes_test

from usuarios.views import (
    dashboard,
    registro,
    login_view,
    logout_view,
)


def es_administrador(usuario):
    return usuario.is_authenticated and usuario.is_superuser


# Protege el panel administrativo de Django.
admin.site.login = user_passes_test(
    es_administrador,
    login_url="login"
)(admin.site.login)


urlpatterns = [
    # Panel administrativo de Django
    path("admin/", admin.site.urls),

    # Página principal
    path("", dashboard, name="dashboard"),

    # Autenticación
    path("registro/", registro, name="registro"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),

    # Módulos del sistema
    path("familia/", include("familia.urls")),
    path("medicamentos/", include("salud.urls")),
    path("citas/", include("citas.urls")),
    path("examenes/", include("examenes.urls")),
    path("documentos/", include("documentos.urls")),
]
