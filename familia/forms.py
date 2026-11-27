from django import forms
from .models import IntegranteFamilia


class IntegranteFamiliaForm(forms.ModelForm):

    class Meta:
        model = IntegranteFamilia

        fields = [
            "nombre",
            "apellidos",
            "parentesco",
            "fecha_nacimiento",
            "telefono",
            "correo",
        ]

        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre",
            }),

            "apellidos": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Apellidos",
            }),

            "parentesco": forms.Select(attrs={
                "class": "form-select",
            }),

            "fecha_nacimiento": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
            ),

            "telefono": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Teléfono de contacto",
            }),

            "correo": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "correo@ejemplo.com",
            }),
        }

        labels = {
            "nombre": "Nombre",
            "apellidos": "Apellidos",
            "parentesco": "Parentesco",
            "fecha_nacimiento": "Fecha de nacimiento",
            "telefono": "Teléfono",
            "correo": "Correo electrónico",
        }
