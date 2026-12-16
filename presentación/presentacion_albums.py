"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album
)
from presentación.validaciones import solicitar_entero, solicitar_texto


def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    return solicitar_entero('Ingrese ID del álbum [1-100]: ', 1, 100)


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)

    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)
    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ['Id', 'Id Usuario', 'Título']
    tabla_album.max_width = {'Título': 80}
    tabla_album.add_row([album.get('id'), album.get('userId'), album.get('title')])
    print(tabla_album)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    id_usuario = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Título del álbum: ')
    post_albums(id_usuario, titulo)


def actualizar_album():
    """Solicita los datos de un álbum y actualiza sus campos."""
    id_album = _solicitar_id_album()
    id_usuario = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto('Nuevo título del álbum: ')
    update_album(id_album, id_usuario, titulo)


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    id_album = _solicitar_id_album()
    delete_album(id_album)
