from django import forms

from familia.models import IntegranteFamilia
from .models import DocumentoMedico


class DocumentoMedicoForm(forms.ModelForm):

    class Meta:
        model = DocumentoMedico

        fields = [
            "integrante",
            "nombre",
            "tipo",
            "descripcion",
            "fecha_documento",
            "archivo",
            "enlace",
        ]

        widgets = {
            "integrante": forms.Select(attrs={
                "class": "form-select",
            }),
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del documento",
            }),
            "tipo": forms.Select(attrs={
                "class": "form-select",
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Descripción del documento",
            }),
            "fecha_documento": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
            "archivo": forms.ClearableFileInput(attrs={
                "class": "form-control",
            }),
            "enlace": forms.URLInput(attrs={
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