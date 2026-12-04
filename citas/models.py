from django.db import models
from familia.models import IntegranteFamilia


class CitaMedica(models.Model):

    ESTADO_CHOICES = [
        ("pendiente", "Pendiente"),
        ("confirmada", "Confirmada"),
        ("realizada", "Realizada"),
        ("cancelada", "Cancelada"),
    ]

    integrante = models.ForeignKey(
        IntegranteFamilia,
        on_delete=models.CASCADE,
        related_name="citas_medicas",
        verbose_name="Integrante familiar"
    )

    establecimiento = models.CharField(
        max_length=150,
        verbose_name="Establecimiento de salud"
    )

    profesional = models.CharField(
        max_length=150,
        verbose_name="Profesional o especialista",
        blank=True
    )

    motivo = models.CharField(
        max_length=200,
        verbose_name="Motivo de la cita"
    )

    fecha = models.DateField(
        verbose_name="Fecha de la cita"
    )

    hora = models.TimeField(
        verbose_name="Hora de la cita"
    )

    direccion = models.CharField(
        max_length=200,
        verbose_name="Dirección",
        blank=True
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default="pendiente",
        verbose_name="Estado de la cita"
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
        verbose_name = "Cita médica"
        verbose_name_plural = "Citas médicas"
        ordering = ["fecha", "hora"]

    def __str__(self):
        return f"{self.motivo} - {self.integrante} ({self.fecha})"
