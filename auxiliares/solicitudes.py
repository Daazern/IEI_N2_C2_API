"""Funciones auxiliares para enviar solicitudes HTTP y procesar respuestas."""

import requests

TIEMPO_ESPERA = 10  # segundos


def enviar_solicitud(metodo, url, **kwargs):
    """Envía una solicitud HTTP y devuelve la respuesta.

    Si ocurre un fallo de conexión (sin internet, tiempo agotado, etc.)
    informa al usuario y devuelve None en lugar de interrumpir la aplicación.
    """
    try:
        return requests.request(metodo, url, timeout=TIEMPO_ESPERA, **kwargs)
    except requests.exceptions.Timeout:
        print('Error de conexión: la API tardó demasiado en responder.')
    except requests.exceptions.ConnectionError:
        print('Error de conexión: no se pudo contactar a la API. '
              'Revise su conexión a internet.')
    except requests.exceptions.RequestException as error:
        print(f'Error al realizar la solicitud: {error}')
    return None


def es_exitosa(respuesta):
    """Indica si la respuesta existe y su código HTTP pertenece al rango 2xx."""
    return respuesta is not None and 200 <= respuesta.status_code < 300


def leer_json(respuesta):
    """Devuelve el contenido JSON de la respuesta o None si no es válido."""
    if not respuesta.content:
        return None
    try:
        return respuesta.json()
    except ValueError:
        print('La API devolvió una respuesta que no tiene formato JSON válido.')
        return None


def describir_error(respuesta):
    """Devuelve un texto breve con el código HTTP de una respuesta de error."""
    motivo = f' {respuesta.reason}' if respuesta.reason else ''
    return f'HTTP {respuesta.status_code}{motivo}'
