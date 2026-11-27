from django.db import models
from django.conf import settings


class IntegranteFamilia(models.Model):

    PARENTESCO_CHOICES = [
        ("titular", "Titular"),
        ("pareja", "Pareja"),
        ("hijo", "Hijo/a"),
        ("padre", "Padre"),
        ("madre", "Madre"),
        ("hermano", "Hermano/a"),
        ("abuelo", "Abuelo/a"),
        ("otro", "Otro"),
    ]

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="integrantes_familia"
    )

    nombre = models.CharField(
        max_length=100,
        verbose_name="Nombre"
    )

    apellidos = models.CharField(
        max_length=150,
        verbose_name="Apellidos"
    )

    parentesco = models.CharField(
        max_length=20,
        choices=PARENTESCO_CHOICES,
        verbose_name="Parentesco"
    )

    fecha_nacimiento = models.DateField(
        null=True,
        blank=True,
        verbose_name="Fecha de nacimiento"
    )

    telefono = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Teléfono"
    )

    correo = models.EmailField(
        blank=True,
        verbose_name="Correo electrónico"
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de registro"
    )

    class Meta:
        verbose_name = "Integrante familiar"
        verbose_name_plural = "Integrantes familiares"
        ordering = ["nombre", "apellidos"]

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"
