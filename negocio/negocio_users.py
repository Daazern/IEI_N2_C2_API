"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import users_url
from auxiliares.formatos import formatear_direccion, formatear_empresa
from auxiliares.solicitudes import (
    enviar_solicitud,
    es_exitosa,
    leer_json,
    describir_error
)


def _construir_usuario(name, username, email, address, phone, website, company):
    """Arma el cuerpo JSON de un usuario.

    address y company son diccionarios porque la API los maneja como objetos
    anidados:
      address = {'street', 'suite', 'city', 'zipcode', 'geo': {'lat', 'lng'}}
      company = {'name', 'catchPhrase', 'bs'}
    """
    return {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = enviar_solicitud('GET', users_url)
    if respuesta is None:
        return tabla

    if es_exitosa(respuesta):
        usuarios = leer_json(respuesta)
        if usuarios:
            tabla.field_names = [
                'Id', 'Nombre', 'Usuario', 'Email', 'Dirección',
                'Teléfono', 'Sitio web', 'Empresa'
            ]
            tabla.max_width = {
                'Id': 5,
                'Nombre': 20,
                'Usuario': 15,
                'Email': 25,
                'Dirección': 40,
                'Teléfono': 22,
                'Sitio web': 18,
                'Empresa': 22
            }
            for usuario in usuarios:
                tabla.add_row([
                    usuario.get('id'),
                    usuario.get('name'),
                    usuario.get('username'),
                    usuario.get('email'),
                    formatear_direccion(usuario.get('address')),
                    usuario.get('phone'),
                    usuario.get('website'),
                    formatear_empresa(usuario.get('company'))
                ])
        else:
            print('La API no devolvió usuarios.')
    else:
        print(f'No se pudieron obtener los usuarios ({describir_error(respuesta)}).')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = enviar_solicitud('GET', f'{users_url}/{user_id}')
    if respuesta is None:
        return None

    if es_exitosa(respuesta):
        usuario = leer_json(respuesta)
        if usuario:
            return usuario
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id} '
              f'({describir_error(respuesta)}).')

    return None


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario con sus objetos anidados address y company."""
    usuario = _construir_usuario(name, username, email, address, phone, website, company)
    respuesta = enviar_solicitud('POST', users_url, json=usuario)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Usuario creado con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info del usuario: {info}')
    else:
        print(f'No se pudo crear el usuario ({describir_error(respuesta)}).')


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente."""
    usuario = _construir_usuario(name, username, email, address, phone, website, company)
    respuesta = enviar_solicitud('PUT', f'{users_url}/{user_id}', json=usuario)
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Usuario actualizado con éxito (HTTP {respuesta.status_code}):')
        info = leer_json(respuesta)
        if info:
            print(f'Info del usuario: {info}')
    else:
        print(f'No se pudo actualizar el usuario {user_id} '
              f'({describir_error(respuesta)}).')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = enviar_solicitud('DELETE', f'{users_url}/{user_id}')
    if respuesta is None:
        return

    if es_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito (HTTP {respuesta.status_code}).')
    else:
        print(f'No se pudo eliminar el usuario {user_id} '
              f'({describir_error(respuesta)}).')
