"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)
from presentación.validaciones import (
    solicitar_entero,
    solicitar_texto,
    solicitar_url
)


def _solicitar_id_photo():
    """Solicita un ID de foto dentro del rango disponible."""
    return solicitar_entero('Ingrese ID de la foto [1-5000]: ', 1, 5000)


def _solicitar_datos_photo():
    """Solicita los campos de una foto y los devuelve en una tupla."""
    id_album = solicitar_entero('Ingrese ID del álbum [1-100]: ', 1, 100)
    titulo = solicitar_texto('Título de la foto: ')
    url = solicitar_url('URL de la foto: ')
    url_miniatura = solicitar_url('URL de la miniatura: ')
    return id_album, titulo, url, url_miniatura


def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)
    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']
    tabla_photo.max_width = {'Título': 40, 'URL': 40, 'URL Miniatura': 40}
    tabla_photo.add_row([
        photo.get('id'),
        photo.get('albumId'),
        photo.get('title'),
        photo.get('url'),
        photo.get('thumbnailUrl')
    ])
    print(tabla_photo)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    id_album, titulo, url, url_miniatura = _solicitar_datos_photo()
    post_photos(id_album, titulo, url, url_miniatura)


def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_photo = _solicitar_id_photo()
    id_album, titulo, url, url_miniatura = _solicitar_datos_photo()
    update_photo(id_photo, id_album, titulo, url, url_miniatura)


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)
