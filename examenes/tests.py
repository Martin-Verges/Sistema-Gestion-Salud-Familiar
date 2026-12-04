from datetime import date

from django.test import TestCase
from django.urls import reverse

from usuarios.models import Usuario
from familia.models import IntegranteFamilia
from .models import ExamenMedico


class ExamenMedicoTests(TestCase):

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

        self.examen = ExamenMedico.objects.create(
            integrante=self.integrante,
            nombre="Examen de prueba",
            tipo="Laboratorio",
            establecimiento="Centro Médico de Prueba",
            profesional="Profesional de prueba",
            fecha_solicitud=date(2026, 12, 1),
            estado="solicitado",
            observaciones="Registro de prueba",
            documento_resultado=""
        )

    def test_modelo_crea_examen(self):
        self.assertEqual(ExamenMedico.objects.count(), 1)
        self.assertEqual(self.examen.nombre, "Examen de prueba")
        self.assertEqual(self.examen.estado, "solicitado")

    def test_representacion_textual(self):
        self.assertEqual(
            str(self.examen),
            "Examen de prueba - Juan Pérez"
        )

    def test_listado_requiere_autenticacion(self):
        respuesta = self.client.get(
            reverse("examenes_listado")
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_listado_muestra_solo_examenes_propios(self):
        ExamenMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Examen ajeno",
            tipo="Laboratorio",
            establecimiento="Centro Ajeno",
            fecha_solicitud=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse("examenes_listado")
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Examen de prueba")
        self.assertNotContains(respuesta, "Examen ajeno")
        self.assertEqual(respuesta.context["examenes"].count(), 1)

    def test_registrar_examen(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("examenes_registrar"),
            {
                "integrante": self.integrante.pk,
                "nombre": "Nuevo examen",
                "tipo": "Laboratorio",
                "establecimiento": "Centro Médico Nuevo",
                "profesional": "Profesional de prueba",
                "fecha_solicitud": "2026-12-02",
                "fecha_realizacion": "",
                "estado": "solicitado",
                "observaciones": "Prueba automatizada",
                "documento_resultado": ""
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("examenes_listado")
        )

        self.assertTrue(
            ExamenMedico.objects.filter(
                integrante=self.integrante,
                nombre="Nuevo examen"
            ).exists()
        )

    def test_actualizar_examen(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("examenes_actualizar", args=[self.examen.pk]),
            {
                "integrante": self.integrante.pk,
                "nombre": "Examen actualizado",
                "tipo": "Laboratorio",
                "establecimiento": "Centro Médico Actualizado",
                "profesional": "Profesional de prueba",
                "fecha_solicitud": "2026-12-01",
                "fecha_realizacion": "2026-12-05",
                "estado": "realizado",
                "observaciones": "Actualización automatizada",
                "documento_resultado": "https://example.com/resultado"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("examenes_listado")
        )

        self.examen.refresh_from_db()
        self.assertEqual(self.examen.nombre, "Examen actualizado")
        self.assertEqual(self.examen.estado, "realizado")

    def test_usuario_no_puede_editar_examen_ajeno(self):
        examen_ajeno = ExamenMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Examen privado",
            tipo="Laboratorio",
            establecimiento="Centro Ajeno",
            fecha_solicitud=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse("examenes_actualizar", args=[examen_ajeno.pk])
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_no_puede_eliminar_examen_ajeno(self):
        examen_ajeno = ExamenMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Examen privado",
            tipo="Laboratorio",
            establecimiento="Centro Ajeno",
            fecha_solicitud=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("examenes_eliminar", args=[examen_ajeno.pk])
        )

        self.assertEqual(respuesta.status_code, 404)

        self.assertTrue(
            ExamenMedico.objects.filter(pk=examen_ajeno.pk).exists()
        )
