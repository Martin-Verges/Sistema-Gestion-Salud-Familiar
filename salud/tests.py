from datetime import date

from django.test import TestCase
from django.urls import reverse

from usuarios.models import Usuario
from familia.models import IntegranteFamilia
from .models import Medicamento


class MedicamentoTests(TestCase):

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

        self.medicamento = Medicamento.objects.create(
            integrante=self.integrante,
            nombre="Medicamento de prueba",
            dosis="500 mg",
            frecuencia="Según registro",
            fecha_inicio=date(2026, 12, 1),
            observaciones="Registro de prueba"
        )

    def test_modelo_crea_medicamento(self):
        self.assertEqual(Medicamento.objects.count(), 1)
        self.assertEqual(
            self.medicamento.nombre,
            "Medicamento de prueba"
        )

    def test_representacion_textual(self):
        self.assertEqual(
            str(self.medicamento),
            "Medicamento de prueba - Juan Pérez"
        )

    def test_listado_requiere_autenticacion(self):
        respuesta = self.client.get(
            reverse("medicamentos_listado")
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_listado_muestra_solo_registros_propios(self):
        Medicamento.objects.create(
            integrante=self.otro_integrante,
            nombre="Registro ajeno",
            dosis="100 mg",
            frecuencia="Registro de prueba",
            fecha_inicio=date(2026, 12, 1)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse("medicamentos_listado")
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Medicamento de prueba")
        self.assertNotContains(respuesta, "Registro ajeno")
        self.assertEqual(
            respuesta.context["medicamentos"].count(),
            1
        )

    def test_registrar_medicamento(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("medicamentos_registrar"),
            {
                "integrante": self.integrante.pk,
                "nombre": "Nuevo registro",
                "dosis": "250 mg",
                "frecuencia": "Según registro",
                "fecha_inicio": "2026-12-02",
                "fecha_termino": "",
                "observaciones": "Prueba automatizada"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("medicamentos_listado")
        )

        self.assertTrue(
            Medicamento.objects.filter(
                integrante=self.integrante,
                nombre="Nuevo registro"
            ).exists()
        )

    def test_actualizar_medicamento(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse(
                "medicamentos_actualizar",
                args=[self.medicamento.pk]
            ),
            {
                "integrante": self.integrante.pk,
                "nombre": "Registro actualizado",
                "dosis": "750 mg",
                "frecuencia": "Según registro",
                "fecha_inicio": "2026-12-01",
                "fecha_termino": "",
                "observaciones": "Actualización de prueba"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("medicamentos_listado")
        )

        self.medicamento.refresh_from_db()
        self.assertEqual(
            self.medicamento.nombre,
            "Registro actualizado"
        )

    def test_usuario_no_puede_editar_medicamento_ajeno(self):
        medicamento_ajeno = Medicamento.objects.create(
            integrante=self.otro_integrante,
            nombre="Registro privado",
            dosis="100 mg",
            frecuencia="Registro de prueba",
            fecha_inicio=date(2026, 12, 1)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse(
                "medicamentos_actualizar",
                args=[medicamento_ajeno.pk]
            )
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_no_puede_eliminar_medicamento_ajeno(self):
        medicamento_ajeno = Medicamento.objects.create(
            integrante=self.otro_integrante,
            nombre="Registro privado",
            dosis="100 mg",
            frecuencia="Registro de prueba",
            fecha_inicio=date(2026, 12, 1)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse(
                "medicamentos_eliminar",
                args=[medicamento_ajeno.pk]
            )
        )

        self.assertEqual(respuesta.status_code, 404)

        self.assertTrue(
            Medicamento.objects.filter(
                pk=medicamento_ajeno.pk
            ).exists()
        )
