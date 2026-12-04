from datetime import date, time

from django.test import TestCase
from django.urls import reverse

from usuarios.models import Usuario
from familia.models import IntegranteFamilia
from .models import CitaMedica


class CitaMedicaTests(TestCase):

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
            apellidos="Pérez",
            parentesco="hijo"
        )

        self.otro_integrante = IntegranteFamilia.objects.create(
            usuario=self.otro_usuario,
            nombre="Pedro",
            apellidos="González",
            parentesco="hijo"
        )

        self.cita = CitaMedica.objects.create(
            integrante=self.integrante,
            establecimiento="Centro Médico de Prueba",
            profesional="Profesional de prueba",
            motivo="Control general",
            fecha=date(2026, 12, 10),
            hora=time(10, 30),
            direccion="Dirección de prueba",
            estado="pendiente",
            observaciones="Cita de prueba"
        )

    def test_modelo_crea_cita(self):
        self.assertEqual(CitaMedica.objects.count(), 1)
        self.assertEqual(self.cita.motivo, "Control general")
        self.assertEqual(self.cita.estado, "pendiente")

    def test_representacion_textual(self):
        self.assertEqual(
            str(self.cita),
            "Control general - Juan Pérez (2026-12-10)"
        )

    def test_listado_requiere_autenticacion(self):
        respuesta = self.client.get(
            reverse("citas_listado")
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_listado_muestra_solo_citas_propias(self):
        CitaMedica.objects.create(
            integrante=self.otro_integrante,
            establecimiento="Centro Ajeno",
            motivo="Cita privada",
            fecha=date(2026, 12, 11),
            hora=time(11, 0)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse("citas_listado")
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Control general")
        self.assertNotContains(respuesta, "Cita privada")
        self.assertEqual(respuesta.context["citas"].count(), 1)

    def test_registrar_cita(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("citas_registrar"),
            {
                "integrante": self.integrante.pk,
                "establecimiento": "Centro Médico Nuevo",
                "profesional": "Profesional de prueba",
                "motivo": "Consulta de prueba",
                "fecha": "2026-12-15",
                "hora": "12:30",
                "direccion": "Dirección de prueba",
                "estado": "pendiente",
                "observaciones": "Registro automatizado"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("citas_listado")
        )

        self.assertTrue(
            CitaMedica.objects.filter(
                integrante=self.integrante,
                motivo="Consulta de prueba"
            ).exists()
        )

    def test_actualizar_cita(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("citas_actualizar", args=[self.cita.pk]),
            {
                "integrante": self.integrante.pk,
                "establecimiento": "Centro Médico Actualizado",
                "profesional": "Profesional de prueba",
                "motivo": "Control actualizado",
                "fecha": "2026-12-10",
                "hora": "10:30",
                "direccion": "Dirección actualizada",
                "estado": "confirmada",
                "observaciones": "Actualización automatizada"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("citas_listado")
        )

        self.cita.refresh_from_db()
        self.assertEqual(self.cita.motivo, "Control actualizado")
        self.assertEqual(self.cita.estado, "confirmada")

    def test_usuario_no_puede_editar_cita_ajena(self):
        cita_ajena = CitaMedica.objects.create(
            integrante=self.otro_integrante,
            establecimiento="Centro Ajeno",
            motivo="Cita privada",
            fecha=date(2026, 12, 11),
            hora=time(11, 0)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse("citas_actualizar", args=[cita_ajena.pk])
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_no_puede_eliminar_cita_ajena(self):
        cita_ajena = CitaMedica.objects.create(
            integrante=self.otro_integrante,
            establecimiento="Centro Ajeno",
            motivo="Cita privada",
            fecha=date(2026, 12, 11),
            hora=time(11, 0)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("citas_eliminar", args=[cita_ajena.pk])
        )

        self.assertEqual(respuesta.status_code, 404)
        self.assertTrue(
            CitaMedica.objects.filter(pk=cita_ajena.pk).exists()
        )
