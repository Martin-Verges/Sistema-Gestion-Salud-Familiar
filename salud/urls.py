from django.urls import path
from . import views

urlpatterns = [
    path("", views.listado, name="medicamentos_listado"),
    path("registrar/", views.registrar, name="medicamentos_registrar"),
    path("editar/<int:pk>/", views.actualizar, name="medicamentos_actualizar"),
    path("eliminar/<int:pk>/", views.eliminar, name="medicamentos_eliminar"),
]
