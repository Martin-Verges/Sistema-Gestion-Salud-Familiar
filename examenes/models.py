from django.db import models
from familia.models import IntegranteFamilia


class ExamenMedico(models.Model):

    ESTADO_CHOICES = [
        ("solicitado", "Solicitado"),
        ("programado", "Programado"),
        ("realizado", "Realizado"),
        ("cancelado", "Cancelado"),
    ]

    integrante = models.ForeignKey(
        IntegranteFamilia,
        on_delete=models.CASCADE,
        related_name="examenes_medicos",
        verbose_name="Integrante familiar"
    )

    nombre = models.CharField(
        max_length=150,
        verbose_name="Nombre del examen"
    )

    tipo = models.CharField(
        max_length=100,
        verbose_name="Tipo de examen"
    )

    establecimiento = models.CharField(
        max_length=150,
        verbose_name="Establecimiento o laboratorio"
    )

    profesional = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Profesional solicitante"
    )

    fecha_solicitud = models.DateField(
        verbose_name="Fecha de solicitud"
    )

    fecha_realizacion = models.DateField(
        null=True,
        blank=True,
        verbose_name="Fecha de realización"
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default="solicitado",
        verbose_name="Estado del examen"
    )

    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones"
    )

    documento_resultado = models.URLField(
        max_length=500,
        blank=True,
        verbose_name="Enlace al documento de resultado"
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de registro"
    )

    class Meta:
        verbose_name = "Examen médico"
        verbose_name_plural = "Exámenes médicos"
        ordering = ["-fecha_solicitud"]

    def __str__(self):
        return f"{self.nombre} - {self.integrante}"
