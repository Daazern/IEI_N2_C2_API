"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import comments_url
from auxiliares.solicitudes import (
    enviar_solicitud,
    es_exitosa,
    leer_json,
    describir_error
)


def get_comments(tabla: PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    respuesta = enviar_solicitud('GET', comments_url)
    if respuesta is None:
        return tabla

    if es_exitosa(respuesta):
        comentarios = leer_json(respuesta)
        if comentarios:
            tabla.field_names = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
            tabla.max_width = {
                'Id': 10,
                'Id Publicación': 10,
                'Nombre': 30,
                'Email': 30,
                'Contenido': 80
            }
            for comentario in comentarios:
                tabla.add_row([
                    comentario.get('id'),
                    comentario.get('postId'),
                    comentario.get('name'),
                    comentario.get('email'),
                    comentario.get('body')
                ])
        else:
            print('La API no devolvió comentarios.')
    else:
        print(f'No se pudieron obtener los comentarios ({describir_error(respuesta)}).')

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    respuesta = enviar_solicitud('GET', f'{comments_url}/{comment_id}')
    if respuesta is None:
        return None

    if es_exitosa(respuesta):
        comentario = leer_json(respuesta)
        if comentario:
            return comentario
        print(f'La API no devolvió el comentario {comment_id}.')
    else:
        print(f'No se pudo obtener el comentario {comment_id} '
              f'({describir_error(respuesta)}).')

    return None


def post_comments(post_id, name, email, body):
    """Crea un comentario asociado a la publicación indicada."""
    comentario = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = enviar_solicitud('POST', comments_url, json=comentario)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Comentario creado con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info del comentario: {info}')
    else:
        print(f'No se pudo crear el comentario ({describir_error(respuesta)}).')


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente."""
    comentario = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = enviar_solicitud('PUT', f'{comments_url}/{comment_id}', json=comentario)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Comentario actualizado con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info del comentario: {info}')
    else:
        print(f'No se pudo actualizar el comentario {comment_id} '
              f'({describir_error(respuesta)}).')


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    respuesta = enviar_solicitud('DELETE', f'{comments_url}/{comment_id}')
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Comentario {comment_id} eliminado con éxito '
              f'(HTTP {respuesta.status_code}).')
    else:
        print(f'No se pudo eliminar el comentario {comment_id} '
              f'({describir_error(respuesta)}).')
