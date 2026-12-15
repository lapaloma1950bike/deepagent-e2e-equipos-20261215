"""Interfaz de línea de comandos para minicalc.

Uso: `python -m minicalc.cli <operación> <numero> <numero>`
"""

import argparse
import sys

from minicalc import add, div, mul, sub

OPERACIONES = {
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div,
}


def build_parser():
    """Devuelve el parser de argumentos del CLI."""
    parser = argparse.ArgumentParser(
        prog="minicalc",
        description="Calcula una operación aritmética entre dos números.",
    )
    parser.add_argument(
        "operacion",
        choices=sorted(OPERACIONES),
        help="operación a realizar",
    )
    parser.add_argument("a", type=float, help="primer número")
    parser.add_argument("b", type=float, help="segundo número")
    return parser


def _formatea(valor):
    """Devuelve el resultado como texto, sin `.0` cuando es entero."""
    if isinstance(valor, float) and valor.is_integer():
        return str(int(valor))
    return str(valor)


def main(argv=None):
    """Ejecuta el CLI y devuelve el código de salida."""
    args = build_parser().parse_args(argv)
    try:
        resultado = OPERACIONES[args.operacion](args.a, args.b)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(_formatea(resultado))
    return 0


if __name__ == "__main__":
    sys.exit(main())
