from django import forms
from .models import CitaMedica
from familia.models import IntegranteFamilia


class CitaMedicaForm(forms.ModelForm):

    class Meta:
        model = CitaMedica

        fields = [
            "integrante",
            "establecimiento",
            "profesional",
            "motivo",
            "fecha",
            "hora",
            "direccion",
            "estado",
            "observaciones",
        ]

        widgets = {
            "integrante": forms.Select(attrs={
                "class": "form-select"
            }),

            "establecimiento": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del establecimiento"
            }),

            "profesional": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del profesional o especialista"
            }),

            "motivo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Motivo de la cita"
            }),

            "fecha": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "hora": forms.TimeInput(
                format="%H:%M",
                attrs={
                    "class": "form-control",
                    "type": "time"
                }
            ),

            "direccion": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Dirección del establecimiento"
            }),

            "estado": forms.Select(attrs={
                "class": "form-select"
            }),

            "observaciones": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Observaciones adicionales",
                "rows": 3
            }),
        }

        labels = {
            "integrante": "Integrante familiar",
            "establecimiento": "Establecimiento de salud",
            "profesional": "Profesional o especialista",
            "motivo": "Motivo de la cita",
            "fecha": "Fecha de la cita",
            "hora": "Hora de la cita",
            "direccion": "Dirección",
            "estado": "Estado de la cita",
            "observaciones": "Observaciones",
        }

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["integrante"].queryset = (
            IntegranteFamilia.objects.filter(usuario=usuario)
            if usuario is not None
            else IntegranteFamilia.objects.none()
        )
