"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.formatos import formatear_booleano
from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
)
from presentación.validaciones import (
    solicitar_entero,
    solicitar_texto,
    solicitar_booleano
)


def _solicitar_id_todo():
    """Solicita un ID de tarea dentro del rango disponible."""
    return solicitar_entero('Ingrese ID de la tarea [1-200]: ', 1, 200)


def _solicitar_datos_todo(prefijo=''):
    """Solicita los campos de una tarea y los devuelve en una tupla."""
    id_usuario = solicitar_entero('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto(f'{prefijo}título de la tarea: ')
    completada = solicitar_booleano('¿La tarea está completada? [s/n]: ')
    return id_usuario, titulo, completada


def obtener_todos():
    """Consulta las tareas en negocio y las muestra en una tabla."""
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla_todo.max_width = {'Título': 80}
    tabla_todo.add_row([
        todo.get('id'),
        todo.get('userId'),
        todo.get('title'),
        formatear_booleano(todo.get('completed'))
    ])
    print(tabla_todo)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    id_usuario, titulo, completada = _solicitar_datos_todo('Ingrese el ')
    post_todos(id_usuario, titulo, completada)


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    id_todo = _solicitar_id_todo()
    id_usuario, titulo, completada = _solicitar_datos_todo('Ingrese el nuevo ')
    update_todo(id_todo, id_usuario, titulo, completada)


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)
