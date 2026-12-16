"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.formatos import formatear_direccion, formatear_empresa
from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)
from presentación.validaciones import (
    solicitar_entero,
    solicitar_texto,
    solicitar_email,
    solicitar_coordenada
)


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    return solicitar_entero('Ingrese ID del usuario [1-10]: ', 1, 10)


def _solicitar_datos_user():
    """Solicita los campos de un usuario, incluidos los objetos anidados.

    Devuelve (nombre, usuario, email, address, telefono, sitio_web, company).
    """
    nombre = solicitar_texto('Nombre completo: ')
    usuario = solicitar_texto('Nombre de usuario: ')
    email = solicitar_email('Email: ')

    print('-- Dirección --')
    direccion = {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Suite / Departamento: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código postal: '),
        'geo': {
            'lat': solicitar_coordenada('Latitud [-90 a 90]: ', -90, 90),
            'lng': solicitar_coordenada('Longitud [-180 a 180]: ', -180, 180)
        }
    }

    telefono = solicitar_texto('Teléfono: ')
    sitio_web = solicitar_texto('Sitio web: ')

    print('-- Empresa --')
    empresa = {
        'name': solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': solicitar_texto('Eslogan de la empresa: '),
        'bs': solicitar_texto('Rubro / descripción de negocio: ')
    }

    return nombre, usuario, email, direccion, telefono, sitio_web, empresa


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente con todo su detalle."""
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ['Campo', 'Valor']
    tabla_user.align['Valor'] = 'l'
    tabla_user.add_rows([
        ['Id', user.get('id')],
        ['Nombre', user.get('name')],
        ['Usuario', user.get('username')],
        ['Email', user.get('email')],
        ['Dirección', formatear_direccion(user.get('address'), con_geo=True)],
        ['Teléfono', user.get('phone')],
        ['Sitio web', user.get('website')],
        ['Empresa', formatear_empresa(user.get('company'), completo=True)]
    ])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    datos = _solicitar_datos_user()
    post_users(*datos)


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_user = _solicitar_id_user()
    datos = _solicitar_datos_user()
    update_user(id_user, *datos)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_user = _solicitar_id_user()
    delete_user(id_user)
