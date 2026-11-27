from django.db import models
from familia.models import IntegranteFamilia


class Medicamento(models.Model):

    integrante = models.ForeignKey(
        IntegranteFamilia,
        on_delete=models.CASCADE,
        related_name="medicamentos",
        verbose_name="Integrante familiar"
    )

    nombre = models.CharField(
        max_length=150,
        verbose_name="Nombre del medicamento"
    )

    dosis = models.CharField(
        max_length=100,
        verbose_name="Dosis registrada"
    )

    frecuencia = models.CharField(
        max_length=150,
        verbose_name="Frecuencia registrada"
    )

    fecha_inicio = models.DateField(
        verbose_name="Fecha de inicio"
    )

    fecha_termino = models.DateField(
        null=True,
        blank=True,
        verbose_name="Fecha de término"
    )

    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones"
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de registro"
    )

    class Meta:
        verbose_name = "Medicamento"
        verbose_name_plural = "Medicamentos"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} - {self.integrante}"
