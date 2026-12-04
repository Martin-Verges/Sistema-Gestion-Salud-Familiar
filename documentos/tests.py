from datetime import date
from tempfile import TemporaryDirectory

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from usuarios.models import Usuario
from familia.models import IntegranteFamilia
from .models import DocumentoMedico


class DocumentoMedicoTests(TestCase):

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

        self.documento = DocumentoMedico.objects.create(
            integrante=self.integrante,
            nombre="Documento de prueba",
            tipo="informe",
            descripcion="Documento para pruebas automatizadas",
            fecha_documento=date(2026, 12, 1),
            enlace="https://example.com/documento"
        )

    def test_modelo_crea_documento(self):
        self.assertEqual(DocumentoMedico.objects.count(), 1)
        self.assertEqual(self.documento.nombre, "Documento de prueba")
        self.assertEqual(self.documento.tipo, "informe")

    def test_representacion_textual(self):
        self.assertEqual(
            str(self.documento),
            "Documento de prueba - Juan Pérez"
        )

    def test_listado_requiere_autenticacion(self):
        respuesta = self.client.get(
            reverse("documentos_listado")
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_listado_muestra_solo_documentos_propios(self):
        DocumentoMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Documento ajeno",
            tipo="receta",
            fecha_documento=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse("documentos_listado")
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Documento de prueba")
        self.assertNotContains(respuesta, "Documento ajeno")
        self.assertEqual(
            respuesta.context["documentos"].count(),
            1
        )

    def test_registrar_documento(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse("documentos_registrar"),
            {
                "integrante": self.integrante.pk,
                "nombre": "Nuevo documento",
                "tipo": "certificado",
                "descripcion": "Prueba automatizada",
                "fecha_documento": "2026-12-02",
                "enlace": "https://example.com/nuevo"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("documentos_listado")
        )

        self.assertTrue(
            DocumentoMedico.objects.filter(
                integrante=self.integrante,
                nombre="Nuevo documento"
            ).exists()
        )

    def test_actualizar_documento(self):
        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse(
                "documentos_actualizar",
                args=[self.documento.pk]
            ),
            {
                "integrante": self.integrante.pk,
                "nombre": "Documento actualizado",
                "tipo": "examen",
                "descripcion": "Actualización de prueba",
                "fecha_documento": "2026-12-01",
                "enlace": "https://example.com/actualizado"
            }
        )

        self.assertRedirects(
            respuesta,
            reverse("documentos_listado")
        )

        self.documento.refresh_from_db()

        self.assertEqual(
            self.documento.nombre,
            "Documento actualizado"
        )

        self.assertEqual(self.documento.tipo, "examen")

    def test_usuario_no_puede_editar_documento_ajeno(self):
        documento_ajeno = DocumentoMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Documento privado",
            tipo="informe",
            fecha_documento=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse(
                "documentos_actualizar",
                args=[documento_ajeno.pk]
            )
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_no_puede_eliminar_documento_ajeno(self):
        documento_ajeno = DocumentoMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Documento privado",
            tipo="informe",
            fecha_documento=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.post(
            reverse(
                "documentos_eliminar",
                args=[documento_ajeno.pk]
            )
        )

        self.assertEqual(respuesta.status_code, 404)

        self.assertTrue(
            DocumentoMedico.objects.filter(
                pk=documento_ajeno.pk
            ).exists()
        )

    def test_subida_de_archivo(self):
        with TemporaryDirectory() as directorio:
            with self.settings(MEDIA_ROOT=directorio):
                self.client.force_login(self.usuario)

                archivo = SimpleUploadedFile(
                    "documento_prueba.txt",
                    b"Contenido de prueba",
                    content_type="text/plain"
                )

                respuesta = self.client.post(
                    reverse("documentos_registrar"),
                    {
                        "integrante": self.integrante.pk,
                        "nombre": "Documento con archivo",
                        "tipo": "otro",
                        "descripcion": "Archivo de prueba",
                        "fecha_documento": "2026-12-03",
                        "enlace": "",
                        "archivo": archivo,
                    }
                )

                self.assertRedirects(
                    respuesta,
                    reverse("documentos_listado")
                )

                documento = DocumentoMedico.objects.get(
                    nombre="Documento con archivo"
                )

                self.assertTrue(documento.archivo)

                self.assertTrue(
                    documento.archivo.storage.exists(
                        documento.archivo.name
                    )
                )

    def test_usuario_puede_descargar_su_documento(self):
        with TemporaryDirectory() as directorio:
            with self.settings(MEDIA_ROOT=directorio):
                archivo = SimpleUploadedFile(
                    "archivo_privado.txt",
                    b"Contenido privado de prueba",
                    content_type="text/plain"
                )

                self.documento.archivo = archivo
                self.documento.save()

                self.client.force_login(self.usuario)

                respuesta = self.client.get(
                    reverse(
                        "documentos_descargar",
                        args=[self.documento.pk]
                    )
                )

                self.assertEqual(respuesta.status_code, 200)

                self.assertTrue(
                    respuesta["Content-Disposition"].startswith(
                        "attachment"
                    )
                )

                respuesta.close()

    def test_usuario_no_puede_descargar_documento_ajeno(self):
        documento_ajeno = DocumentoMedico.objects.create(
            integrante=self.otro_integrante,
            nombre="Documento privado",
            tipo="informe",
            fecha_documento=date(2026, 12, 2)
        )

        self.client.force_login(self.usuario)

        respuesta = self.client.get(
            reverse(
                "documentos_descargar",
                args=[documento_ajeno.pk]
            )
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_eliminar_documento_elimina_archivo_fisico(self):
        with TemporaryDirectory() as directorio:
            with self.settings(MEDIA_ROOT=directorio):
                archivo = SimpleUploadedFile(
                    "archivo_eliminar.txt",
                    b"Archivo temporal de prueba",
                    content_type="text/plain"
                )

                self.documento.archivo = archivo
                self.documento.save()

                nombre_archivo = self.documento.archivo.name

                self.assertTrue(
                    self.documento.archivo.storage.exists(
                        nombre_archivo
                    )
                )

                self.client.force_login(self.usuario)

                respuesta = self.client.post(
                    reverse(
                        "documentos_eliminar",
                        args=[self.documento.pk]
                    )
                )

                self.assertRedirects(
                    respuesta,
                    reverse("documentos_listado")
                )

                self.assertFalse(
                    self.documento.archivo.storage.exists(
                        nombre_archivo
                    )
                )

                self.assertFalse(
                    DocumentoMedico.objects.filter(
                        pk=self.documento.pk
                    ).exists()
                )
