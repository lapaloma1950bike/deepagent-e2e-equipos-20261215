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


def factorial(n):
    """Devuelve el factorial de `n`."""
    if n < 0:
        raise ValueError("`n` no puede ser negativo")
    resultado = 1
    for factor in range(2, n + 1):
        resultado *= factor
    return resultado
