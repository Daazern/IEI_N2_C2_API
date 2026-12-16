"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
)
from presentación.validaciones import (
    solicitar_entero,
    solicitar_texto,
    solicitar_email
)


def _solicitar_id_comment():
    """Solicita un ID de comentario dentro del rango disponible."""
    return solicitar_entero('Ingrese ID del comentario [1-500]: ', 1, 500)


def _solicitar_datos_comment():
    """Solicita los campos de un comentario y los devuelve en una tupla."""
    id_post = solicitar_entero('Ingrese ID de la publicación [1-100]: ', 1, 100)
    nombre = solicitar_texto('Nombre del comentario: ')
    email = solicitar_email('Email del autor: ')
    contenido = solicitar_texto('Contenido del comentario: ')
    return id_post, nombre, email, contenido


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
    tabla_comment.max_width = {'Nombre': 30, 'Email': 30, 'Contenido': 80}
    tabla_comment.add_row([
        comment.get('id'),
        comment.get('postId'),
        comment.get('name'),
        comment.get('email'),
        comment.get('body')
    ])
    print(tabla_comment)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    id_post, nombre, email, contenido = _solicitar_datos_comment()
    post_comments(id_post, nombre, email, contenido)


def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comment = _solicitar_id_comment()
    id_post, nombre, email, contenido = _solicitar_datos_comment()
    update_comment(id_comment, id_post, nombre, email, contenido)


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)
