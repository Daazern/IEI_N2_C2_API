"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentación.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)
from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
from presentación.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user
)


def _ejecutar_submenu(grupo, acciones):
    """Muestra el submenú CRUD de un grupo y ejecuta la operación elegida.

    acciones es un diccionario {opción: (etiqueta, función)}. La opción 6
    siempre regresa al menú principal.
    """
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for opcion, (etiqueta, _) in acciones.items():
            print(f"{opcion}. {etiqueta}")
        print("6. Regresar al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def _etiquetas(grupo, singular):
    """Devuelve los textos de las cinco operaciones CRUD de un grupo."""
    return {
        "1": f"Consultar todos los {grupo} (GET)",
        "2": f"Consultar {singular} por ID (GET)",
        "3": f"Crear {singular} (POST)",
        "4": f"Actualizar {singular} (PUT)",
        "5": f"Eliminar {singular} (DELETE)",
    }


def _construir_acciones(grupo, singular, funciones):
    """Une las etiquetas del menú con las cinco funciones de presentación."""
    etiquetas = _etiquetas(grupo, singular)
    return {
        opcion: (etiquetas[opcion], funcion)
        for opcion, funcion in zip(etiquetas, funciones)
    }


def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    acciones = _construir_acciones("posts", "post", (
        obtener_posts, obtener_post_por_id, crear_post,
        actualizar_post, eliminar_post
    ))
    _ejecutar_submenu("posts", acciones)


def menu_comments():
    """Solicita y ejecuta una operación GET o CRUD para el grupo comments."""
    acciones = _construir_acciones("comments", "comment", (
        obtener_comments, obtener_comment_por_id, crear_comment,
        actualizar_comment, eliminar_comment
    ))
    _ejecutar_submenu("comments", acciones)


def menu_albums():
    """Solicita y ejecuta una operación GET o CRUD para el grupo albums."""
    acciones = _construir_acciones("albums", "album", (
        obtener_albums, obtener_album_por_id, crear_album,
        actualizar_album, eliminar_album
    ))
    _ejecutar_submenu("albums", acciones)


def menu_photos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo photos."""
    acciones = _construir_acciones("photos", "photo", (
        obtener_photos, obtener_photo_por_id, crear_photo,
        actualizar_photo, eliminar_photo
    ))
    _ejecutar_submenu("photos", acciones)


def menu_todos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo todos."""
    acciones = _construir_acciones("todos", "todo", (
        obtener_todos, obtener_todo_por_id, crear_todo,
        actualizar_todo, eliminar_todo
    ))
    _ejecutar_submenu("todos", acciones)


def menu_users():
    """Solicita y ejecuta una operación GET o CRUD para el grupo users."""
    acciones = _construir_acciones("users", "user", (
        obtener_users, obtener_user_por_id, crear_user,
        actualizar_user, eliminar_user
    ))
    _ejecutar_submenu("users", acciones)


_submenus = {
    "posts": menu_posts,
    "comments": menu_comments,
    "albums": menu_albums,
    "photos": menu_photos,
    "todos": menu_todos,
    "users": menu_users,
}


def menu_principal():
    """Muestra el menú principal y abre el submenú del grupo seleccionado."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("0. Salir")

        seleccion = input("Seleccione el grupo de datos [0-6]: ").strip()
        if seleccion == "0":
            print("Hasta pronto.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            _submenus[grupo]()
            continue

        print("Opción no válida. Intente nuevamente.")
