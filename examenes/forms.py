from django import forms

from familia.models import IntegranteFamilia
from .models import ExamenMedico


class ExamenMedicoForm(forms.ModelForm):

    class Meta:
        model = ExamenMedico

        fields = [
            "integrante",
            "nombre",
            "tipo",
            "establecimiento",
            "profesional",
            "fecha_solicitud",
            "fecha_realizacion",
            "estado",
            "observaciones",
            "documento_resultado",
        ]

        widgets = {
            "integrante": forms.Select(attrs={
                "class": "form-select",
            }),
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej. Examen de sangre",
            }),
            "tipo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej. Laboratorio",
            }),
            "establecimiento": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del centro de salud",
            }),
            "profesional": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Profesional solicitante",
            }),
            "fecha_solicitud": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
            "fecha_realizacion": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
            "estado": forms.Select(attrs={
                "class": "form-select",
            }),
            "observaciones": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Observaciones adicionales",
            }),
            "documento_resultado": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://...",
            }),
        }

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)

        if usuario is not None and usuario.is_superuser:
            self.fields["integrante"].queryset = (
                IntegranteFamilia.objects.all()
            )

        elif usuario is not None:
            self.fields["integrante"].queryset = (
                IntegranteFamilia.objects.filter(usuario=usuario)
            )

        else:
            self.fields["integrante"].queryset = (
                IntegranteFamilia.objects.none()
            )