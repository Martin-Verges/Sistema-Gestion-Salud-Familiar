from django import forms
from django.contrib.auth import get_user_model

from .models import IntegranteFamilia


Usuario = get_user_model()


class IntegranteFamiliaForm(forms.ModelForm):

    usuario = forms.ModelChoiceField(
        queryset=Usuario.objects.none(),
        required=True,
        label="Cuenta propietaria",
        widget=forms.Select(attrs={
            "class": "form-select",
        }),
    )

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

    def __init__(self, *args, usuario_actual=None, **kwargs):
        super().__init__(*args, **kwargs)

        if usuario_actual is not None and usuario_actual.is_superuser:
            self.fields["usuario"].queryset = (
                Usuario.objects.filter(is_active=True).order_by("username")
            )

            self.fields["usuario"].initial = (
                self.instance.usuario_id
                if self.instance and self.instance.pk
                else usuario_actual.pk
            )

        else:
            self.fields.pop("usuario")
