"""Funciones para dar formato legible a los datos anidados de la API."""


def formatear_direccion(direccion, con_geo=False):
    """Convierte el objeto address de un usuario en un texto de una línea."""
    if not isinstance(direccion, dict):
        return ''
    texto = (
        f"{direccion.get('street', '')}, {direccion.get('suite', '')}, "
        f"{direccion.get('city', '')}, CP {direccion.get('zipcode', '')}"
    )
    geo = direccion.get('geo')
    if con_geo and isinstance(geo, dict):
        texto += f" (lat {geo.get('lat', '')}, lng {geo.get('lng', '')})"
    return texto


def formatear_empresa(empresa, completo=False):
    """Convierte el objeto company de un usuario en un texto legible."""
    if not isinstance(empresa, dict):
        return ''
    if not completo:
        return empresa.get('name', '')
    return (
        f"{empresa.get('name', '')} - {empresa.get('catchPhrase', '')} "
        f"({empresa.get('bs', '')})"
    )


def formatear_booleano(valor):
    """Devuelve 'Sí' o 'No' según el valor booleano recibido."""
    return 'Sí' if valor else 'No'
