from django.urls import path
from . import views

urlpatterns = [
    path("", views.listado, name="examenes_listado"),
    path("registrar/", views.registrar, name="examenes_registrar"),
    path("editar/<int:pk>/", views.actualizar, name="examenes_actualizar"),
    path("eliminar/<int:pk>/", views.eliminar, name="examenes_eliminar"),
]
