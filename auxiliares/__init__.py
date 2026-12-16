"""Utilidades y constantes auxiliares compartidas por la aplicación."""

from auxiliares.urls import(
    posts_url,
    comments_url,
    albums_url,
    photos_url,
    todos_url,
    users_url
)

from auxiliares.menus import(
    grupos
)

from auxiliares.solicitudes import (
    enviar_solicitud,
    es_exitosa,
    leer_json,
    describir_error
)

from auxiliares.formatos import (
    formatear_direccion,
    formatear_empresa,
    formatear_booleano
)
