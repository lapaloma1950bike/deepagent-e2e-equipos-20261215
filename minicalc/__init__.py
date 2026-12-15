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


def neg(a):
    """Devuelve la negación de `a`."""
    return -a
