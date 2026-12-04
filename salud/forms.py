from django import forms

from .models import Medicamento
from familia.models import IntegranteFamilia


class MedicamentoForm(forms.ModelForm):

    class Meta:
        model = Medicamento

        fields = [
            "integrante",
            "nombre",
            "dosis",
            "frecuencia",
            "fecha_inicio",
            "fecha_termino",
            "observaciones",
        ]

        widgets = {
            "integrante": forms.Select(attrs={
                "class": "form-select",
            }),
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del medicamento",
            }),
            "dosis": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Información de dosis registrada",
            }),
            "frecuencia": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Frecuencia registrada",
            }),
            "fecha_inicio": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
            ),
            "fecha_termino": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
            ),
            "observaciones": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Observaciones adicionales",
                "rows": 3,
            }),
        }

        labels = {
            "integrante": "Integrante familiar",
            "nombre": "Nombre del medicamento",
            "dosis": "Dosis registrada",
            "frecuencia": "Frecuencia registrada",
            "fecha_inicio": "Fecha de inicio",
            "fecha_termino": "Fecha de término (opcional)",
            "observaciones": "Observaciones",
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