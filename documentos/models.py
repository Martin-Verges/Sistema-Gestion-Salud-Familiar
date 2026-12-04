from django.db import models
from familia.models import IntegranteFamilia


class DocumentoMedico(models.Model):

    TIPO_CHOICES = [
        ("receta", "Receta médica"),
        ("examen", "Resultado de examen"),
        ("informe", "Informe médico"),
        ("certificado", "Certificado médico"),
        ("orden", "Orden médica"),
        ("otro", "Otro documento"),
    ]

    integrante = models.ForeignKey(
        IntegranteFamilia,
        on_delete=models.CASCADE,
        related_name="documentos_medicos",
        verbose_name="Integrante familiar"
    )

    nombre = models.CharField(
        max_length=150,
        verbose_name="Nombre del documento"
    )

    tipo = models.CharField(
        max_length=30,
        choices=TIPO_CHOICES,
        default="otro",
        verbose_name="Tipo de documento"
    )

    descripcion = models.TextField(
        blank=True,
        verbose_name="Descripción"
    )

    fecha_documento = models.DateField(
        verbose_name="Fecha del documento"
    )

    archivo = models.FileField(
        upload_to="documentos_medicos/",
        blank=True,
        null=True,
        verbose_name="Archivo adjunto"
    )

    enlace = models.URLField(
        max_length=500,
        blank=True,
        verbose_name="Enlace externo"
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de registro"
    )

    class Meta:
        verbose_name = "Documento médico"
        verbose_name_plural = "Documentos médicos"
        ordering = ["-fecha_documento"]

    def __str__(self):
        return f"{self.nombre} - {self.integrante}"

    def delete(self, *args, **kwargs):
        archivo = self.archivo
        super().delete(*args, **kwargs)

        if archivo:
            archivo.delete(save=False)
