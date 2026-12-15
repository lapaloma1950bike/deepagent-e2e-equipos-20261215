"""Operaciones aritméticas mínimas."""


def add(a, b):
    """Devuelve la suma de `a` y `b`."""
    return a + b


def sub(a, b):
    """Devuelve la resta de `a` menos `b`."""
    return a - b


def mul(a, b):
    """Devuelve el producto de `a` y `b`."""
    return a * b


def div(a, b):
    """Devuelve el cociente de `a` entre `b`."""
    if b == 0:
        raise ValueError("el divisor no puede ser 0")
    return a / b


def media(valores):
    """Devuelve la media aritmética de `valores`.

    `valores` puede ser cualquier iterable de números.
    Lanza `ValueError` si `valores` está vacío.
    """
    total = 0
    cuenta = 0
    for valor in valores:
        total += valor
        cuenta += 1
    if cuenta == 0:
        raise ValueError("la lista de valores no puede estar vacía")
    return total / cuenta
