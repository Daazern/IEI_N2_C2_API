"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import photos_url
from auxiliares.solicitudes import (
    enviar_solicitud,
    es_exitosa,
    leer_json,
    describir_error
)


def get_photos(tabla: PrettyTable):
    """Carga las fotos en la tabla recibida y la devuelve."""
    respuesta = enviar_solicitud('GET', photos_url)
    if respuesta is None:
        return tabla

    if es_exitosa(respuesta):
        fotos = leer_json(respuesta)
        if fotos:
            tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']
            tabla.max_width = {
                'Id': 10,
                'Id Álbum': 10,
                'Título': 40,
                'URL': 40,
                'URL Miniatura': 40
            }
            for foto in fotos:
                tabla.add_row([
                    foto.get('id'),
                    foto.get('albumId'),
                    foto.get('title'),
                    foto.get('url'),
                    foto.get('thumbnailUrl')
                ])
        else:
            print('La API no devolvió fotos.')
    else:
        print(f'No se pudieron obtener las fotos ({describir_error(respuesta)}).')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = enviar_solicitud('GET', f'{photos_url}/{photo_id}')
    if respuesta is None:
        return None

    if es_exitosa(respuesta):
        foto = leer_json(respuesta)
        if foto:
            return foto
        print(f'La API no devolvió la foto {photo_id}.')
    else:
        print(f'No se pudo obtener la foto {photo_id} '
              f'({describir_error(respuesta)}).')

    return None


def post_photos(album_id, title, url, thumbnail_url):
    """Crea una foto asociada al álbum indicado."""
    foto = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = enviar_solicitud('POST', photos_url, json=foto)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Foto creada con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info de la foto: {info}')
    else:
        print(f'No se pudo crear la foto ({describir_error(respuesta)}).')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    foto = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = enviar_solicitud('PUT', f'{photos_url}/{photo_id}', json=foto)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Foto actualizada con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info de la foto: {info}')
    else:
        print(f'No se pudo actualizar la foto {photo_id} '
              f'({describir_error(respuesta)}).')


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    respuesta = enviar_solicitud('DELETE', f'{photos_url}/{photo_id}')
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Foto {photo_id} eliminada con éxito (HTTP {respuesta.status_code}).')
    else:
        print(f'No se pudo eliminar la foto {photo_id} '
              f'({describir_error(respuesta)}).')
