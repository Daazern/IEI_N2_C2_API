"""Funciones reutilizables para solicitar y validar datos ingresados por el usuario."""

import re

_PATRON_EMAIL = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')


def solicitar_entero(mensaje, minimo=None, maximo=None):
    """Solicita un entero (opcionalmente dentro de un rango) hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        if not texto:
            print('El valor no puede estar vacío.')
            continue
        try:
            numero = int(texto)
        except ValueError:
            print('Ingrese un número entero válido.')
            continue
        if minimo is not None and numero < minimo:
            print(f'El valor debe ser mayor o igual a {minimo}.')
        elif maximo is not None and numero > maximo:
            print(f'El valor debe ser menor o igual a {maximo}.')
        else:
            return numero


def solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('El valor no puede estar vacío.')


def solicitar_email(mensaje):
    """Solicita un correo electrónico con formato básico válido."""
    while True:
        email = input(mensaje).strip()
        if _PATRON_EMAIL.match(email):
            return email
        print('Ingrese un correo electrónico válido (ejemplo: nombre@dominio.com).')


def solicitar_url(mensaje):
    """Solicita una URL que comience con http:// o https:// y no tenga espacios."""
    while True:
        url = input(mensaje).strip()
        if re.match(r'^https?://\S+$', url):
            return url
        print('Ingrese una URL válida que comience con http:// o https://')


def solicitar_booleano(mensaje):
    """Solicita una respuesta sí/no y la devuelve como booleano."""
    while True:
        texto = input(mensaje).strip().lower()
        if texto in ('s', 'si', 'sí', 'true', 'verdadero'):
            return True
        if texto in ('n', 'no', 'false', 'falso'):
            return False
        print("Responda 's' (sí) o 'n' (no).")


def solicitar_coordenada(mensaje, minimo, maximo):
    """Solicita una coordenada decimal dentro de un rango y la devuelve como texto."""
    while True:
        texto = input(mensaje).strip().replace(',', '.')
        if not texto:
            print('El valor no puede estar vacío.')
            continue
        try:
            valor = float(texto)
        except ValueError:
            print('Ingrese un número decimal válido (ejemplo: -37.3159).')
            continue
        if minimo <= valor <= maximo:
            return texto
        print(f'El valor debe estar entre {minimo} y {maximo}.')
