"""
Módulo de validadores.

Funciones puras (sin estado ni efectos secundarios) que validan entradas del
sistema. Al ser puras, son el caso ideal para iniciar con TDD: una entrada
produce siempre la misma salida y los casos límite son fáciles de enumerar.
"""

from __future__ import annotations

import re

# Expresión regular pragmática para validar correos (no pretende cubrir el RFC 5322
# completo, sino los casos habituales de una aplicación de negocio).
_PATRON_EMAIL = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")


def es_email_valido(email: str) -> bool:
    """Indica si `email` tiene un formato de correo electrónico válido.

    Reglas:
        - Debe ser una cadena no vacía.
        - Debe respetar el patrón `local@dominio.tld`.
        - No se permiten espacios en blanco.
    """
    if not isinstance(email, str):
        return False
    email = email.strip()
    if not email or " " in email:
        return False
    return _PATRON_EMAIL.match(email) is not None


def fuerza_contrasena(contrasena: str) -> str:
    """Clasifica la fortaleza de una contraseña en 'debil', 'media' o 'fuerte'.

    Criterios acumulativos:
        - longitud >= 8
        - contiene al menos una letra mayúscula
        - contiene al menos un dígito
        - contiene al menos un caracter especial

    Devuelve:
        'fuerte' si cumple los 4 criterios,
        'media'  si cumple 2 o 3,
        'debil'  si cumple 0 o 1.
    """
    if not isinstance(contrasena, str):
        raise TypeError("La contraseña debe ser una cadena de texto.")

    criterios = 0
    if len(contrasena) >= 8:
        criterios += 1
    if any(c.isupper() for c in contrasena):
        criterios += 1
    if any(c.isdigit() for c in contrasena):
        criterios += 1
    if any(not c.isalnum() for c in contrasena):
        criterios += 1

    if criterios >= 4:
        return "fuerte"
    if criterios >= 2:
        return "media"
    return "debil"


def normalizar_texto(texto: str) -> str:
    """Normaliza un texto: recorta espacios extremos y colapsa espacios internos.

    Útil para limpiar nombres de productos o datos ingresados por el usuario
    antes de almacenarlos.
    """
    if not isinstance(texto, str):
        raise TypeError("Se esperaba una cadena de texto.")
    return " ".join(texto.split())
