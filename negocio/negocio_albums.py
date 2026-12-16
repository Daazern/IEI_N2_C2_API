"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import albums_url
from auxiliares.solicitudes import (
    enviar_solicitud,
    es_exitosa,
    leer_json,
    describir_error
)


def get_albums(tabla: PrettyTable):
    """Carga los álbumes en la tabla recibida y la devuelve."""
    respuesta = enviar_solicitud('GET', albums_url)
    if respuesta is None:
        return tabla

    if es_exitosa(respuesta):
        albumes = leer_json(respuesta)
        if albumes:
            tabla.field_names = ['Id', 'Id Usuario', 'Título']
            tabla.max_width = {
                'Id': 10,
                'Id Usuario': 10,
                'Título': 80
            }
            for album in albumes:
                tabla.add_row([album.get('id'), album.get('userId'), album.get('title')])
        else:
            print('La API no devolvió álbumes.')
    else:
        print(f'No se pudieron obtener los álbumes ({describir_error(respuesta)}).')

    return tabla


def get_album_by_id(album_id):
    """Obtiene y devuelve un álbum por su ID."""
    respuesta = enviar_solicitud('GET', f'{albums_url}/{album_id}')
    if respuesta is None:
        return None

    if es_exitosa(respuesta):
        album = leer_json(respuesta)
        if album:
            return album
        print(f'La API no devolvió el álbum {album_id}.')
    else:
        print(f'No se pudo obtener el álbum {album_id} '
              f'({describir_error(respuesta)}).')

    return None


def post_albums(user_id, title):
    """Crea un álbum asociado al usuario indicado."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = enviar_solicitud('POST', albums_url, json=album)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Álbum creado con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info del álbum: {info}')
    else:
        print(f'No se pudo crear el álbum ({describir_error(respuesta)}).')


def update_album(album_id, user_id, title):
    """Actualiza los datos de un álbum existente."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = enviar_solicitud('PUT', f'{albums_url}/{album_id}', json=album)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Álbum actualizado con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info del álbum: {info}')
    else:
        print(f'No se pudo actualizar el álbum {album_id} '
              f'({describir_error(respuesta)}).')


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    respuesta = enviar_solicitud('DELETE', f'{albums_url}/{album_id}')
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Álbum {album_id} eliminado con éxito (HTTP {respuesta.status_code}).')
    else:
        print(f'No se pudo eliminar el álbum {album_id} '
              f'({describir_error(respuesta)}).')
