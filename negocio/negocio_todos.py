"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import todos_url
from auxiliares.formatos import formatear_booleano
from auxiliares.solicitudes import (
    enviar_solicitud,
    es_exitosa,
    leer_json,
    describir_error
)


def get_todos(tabla: PrettyTable):
    """Carga las tareas en la tabla recibida y la devuelve."""
    respuesta = enviar_solicitud('GET', todos_url)
    if respuesta is None:
        return tabla

    if es_exitosa(respuesta):
        tareas = leer_json(respuesta)
        if tareas:
            tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
            tabla.max_width = {
                'Id': 10,
                'Id Usuario': 10,
                'Título': 80,
                'Completada': 12
            }
            for tarea in tareas:
                tabla.add_row([
                    tarea.get('id'),
                    tarea.get('userId'),
                    tarea.get('title'),
                    formatear_booleano(tarea.get('completed'))
                ])
        else:
            print('La API no devolvió tareas.')
    else:
        print(f'No se pudieron obtener las tareas ({describir_error(respuesta)}).')

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = enviar_solicitud('GET', f'{todos_url}/{todo_id}')
    if respuesta is None:
        return None

    if es_exitosa(respuesta):
        tarea = leer_json(respuesta)
        if tarea:
            return tarea
        print(f'La API no devolvió la tarea {todo_id}.')
    else:
        print(f'No se pudo obtener la tarea {todo_id} '
              f'({describir_error(respuesta)}).')

    return None


def post_todos(user_id, title, completed):
    """Crea una tarea asociada al usuario indicado (completed es booleano)."""
    tarea = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = enviar_solicitud('POST', todos_url, json=tarea)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Tarea creada con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info de la tarea: {info}')
    else:
        print(f'No se pudo crear la tarea ({describir_error(respuesta)}).')


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente."""
    tarea = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = enviar_solicitud('PUT', f'{todos_url}/{todo_id}', json=tarea)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Tarea actualizada con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info de la tarea: {info}')
    else:
        print(f'No se pudo actualizar la tarea {todo_id} '
              f'({describir_error(respuesta)}).')


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    respuesta = enviar_solicitud('DELETE', f'{todos_url}/{todo_id}')
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Tarea {todo_id} eliminada con éxito (HTTP {respuesta.status_code}).')
    else:
        print(f'No se pudo eliminar la tarea {todo_id} '
              f'({describir_error(respuesta)}).')
