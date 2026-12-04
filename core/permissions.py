from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404


def es_administrador(usuario):
    """Comprueba si el usuario es administrador."""
    return usuario.is_authenticated and usuario.is_superuser


def administrador_requerido(view_func):
    """Restringe una vista exclusivamente a administradores."""
    return user_passes_test(
        es_administrador,
        login_url="dashboard"
    )(view_func)


def obtener_registros_usuario(
    modelo,
    usuario,
    relacion="integrante__usuario"
):
    """Devuelve todos los registros al administrador y los propios al usuario."""
    registros = modelo.objects.all()

    if usuario.is_superuser:
        return registros

    return registros.filter(**{relacion: usuario})


def obtener_registro_usuario(
    modelo,
    usuario,
    pk,
    relacion="integrante__usuario"
):
    """Obtiene un registro respetando los permisos de propiedad."""
    registros = obtener_registros_usuario(
        modelo,
        usuario,
        relacion
    )

    return get_object_or_404(registros, pk=pk)
