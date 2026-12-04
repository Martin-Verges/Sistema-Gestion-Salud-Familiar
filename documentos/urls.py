from django.urls import path
from . import views

urlpatterns = [
    path("", views.listado, name="documentos_listado"),
    path("registrar/", views.registrar, name="documentos_registrar"),
    path("editar/<int:pk>/", views.actualizar, name="documentos_actualizar"),
    path("eliminar/<int:pk>/", views.eliminar, name="documentos_eliminar"),
    path("descargar/<int:pk>/", views.descargar, name="documentos_descargar"),
]
