from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario


class RegistroForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        label="Correo electrónico"
    )

    nombre_completo = forms.CharField(
        max_length=150,
        required=False,
        label="Nombre completo"
    )

    telefono = forms.CharField(
        max_length=20,
        required=False,
        label="Teléfono"
    )

    class Meta:
        model = Usuario

        fields = [
            "username",
            "nombre_completo",
            "email",
            "telefono",
            "password1",
            "password2",
        ]

        labels = {
            "username": "Nombre de usuario",
            "password1": "Contraseña",
            "password2": "Confirmar contraseña",
        }

        widgets = {
            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ingresa un nombre de usuario"
            }),

            "nombre_completo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre y apellido"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "correo@ejemplo.com"
            }),

            "telefono": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Teléfono de contacto"
            }),

            "password1": forms.PasswordInput(attrs={
                "class": "form-control",
                "placeholder": "Crear contraseña"
            }),

            "password2": forms.PasswordInput(attrs={
                "class": "form-control",
                "placeholder": "Confirmar contraseña"
            }),
        }

    def save(self, commit=True):

        usuario = super().save(commit=False)

        usuario.email = self.cleaned_data["email"]
        usuario.nombre_completo = self.cleaned_data["nombre_completo"]
        usuario.telefono = self.cleaned_data["telefono"]

        if commit:
            usuario.save()

        return usuario
