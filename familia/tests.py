from datetime import date

from django.test import TestCase
from django.urls import reverse

from usuarios.models import Usuario
from .models import IntegranteFamilia


class IntegranteFamiliaTests(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="usuario_prueba",
            email="prueba@example.com",
            password="ClavePrueba123"
        )

        self.otro_usuario = Usuario.objects.create_user(
            username="otro_usuario",
            email="otro@example.com",
            password="ClavePrueba123"
        )

        self.integrante = IntegranteFamilia.objects.create(
            usuario=self.usuario,
            nombre="Juan",
            apellidos="Pérez González",
            parentesco="hijo",
            fecha_nacimiento=date(2010, 5, 15),
            telefono="912345678",
            correo="juan@example.com"
        )

    def test_modelo_crea_integrante(self):
        self.assertEqual(IntegranteFamilia.objects.count(), 1)
        self.assertEqual(self.integrante.nombre, "Juan")
        self.assertEqual(self.integrante.parentesco, "hijo")

    def test_representacion_textual(self):
        self.assertEqual(str(self.integrante), "Juan Pérez González")

    def test_listado_requiere_autenticacion(self):
        respuesta = self.client.get(reverse("familia_listado"))
        self.assertEqual(respuesta.status_code, 302)

    def test_listado_muestra_integrantes_del_usuario(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.get(reverse("familia_listado"))

        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Juan")
        self.assertEqual(len(respuesta.context["integrantes"]), 1)

    def test_registrar_integrante(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("familia_registrar"),
            {
                "nombre": "María",
                "apellidos": "Pérez González",
                "parentesco": "madre",
                "fecha_nacimiento": "1985-03-20",
                "telefono": "987654321",
                "correo": "maria@example.com",
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("familia_listado")
        )

        self.assertTrue(
            IntegranteFamilia.objects.filter(
                usuario=self.usuario,
                nombre="María"
            ).exists()
        )

    def test_actualizar_integrante(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("familia_actualizar", args=[self.integrante.pk]),
            {
                "nombre": "Juan Carlos",
                "apellidos": "Pérez González",
                "parentesco": "hijo",
                "fecha_nacimiento": "2010-05-15",
                "telefono": "912345678",
                "correo": "juan@example.com",
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("familia_listado")
        )

        self.integrante.refresh_from_db()
        self.assertEqual(self.integrante.nombre, "Juan Carlos")

    def test_usuario_no_puede_editar_integrante_ajeno(self):
        self.client.force_login(self.otro_usuario)

        respuesta = self.client.get(
            reverse("familia_actualizar", args=[self.integrante.pk])
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_no_puede_eliminar_integrante_ajeno(self):
        self.client.force_login(self.otro_usuario)

        respuesta = self.client.post(
            reverse("familia_eliminar", args=[self.integrante.pk])
        )

        self.assertEqual(respuesta.status_code, 404)
        self.assertTrue(
            IntegranteFamilia.objects.filter(pk=self.integrante.pk).exists()
        )
