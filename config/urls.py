from django.contrib import admin
from django.urls import path, include

from usuarios.views import dashboard, registro, login_view, logout_view


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", dashboard, name="dashboard"),

    path("registro/", registro, name="registro"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),

    path("familia/", include("familia.urls")),
    path("medicamentos/", include("salud.urls")),
    path("citas/", include("citas.urls")),
    path("examenes/", include("examenes.urls")),
    path("documentos/", include("documentos.urls")),
]
