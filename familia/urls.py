from django.urls import path

from . import views


urlpatterns = [
    path("", views.listado, name="familia_listado"),

    path("registrar/", views.registrar, name="familia_registrar"),

    path("editar/<int:pk>/", views.actualizar, name="familia_actualizar"),

    path("eliminar/<int:pk>/", views.eliminar, name="familia_eliminar"),
]
