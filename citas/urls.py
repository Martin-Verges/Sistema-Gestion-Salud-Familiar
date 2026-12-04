from django.urls import path
from . import views


urlpatterns = [
    path("", views.listado, name="citas_listado"),
    path("registrar/", views.registrar, name="citas_registrar"),
    path("editar/<int:pk>/", views.actualizar, name="citas_actualizar"),
    path("eliminar/<int:pk>/", views.eliminar, name="citas_eliminar"),
]
