
from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):

    email = models.EmailField(
        unique=True,
        verbose_name="Correo electrónico"
    )

    nombre_completo = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Nombre completo"
    )

    telefono = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Teléfono"
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de creación"
    )

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return self.username
