minicalc: calculadora mínima de ejemplo para el E2E de equipos de DeepAgents (2026-12-15).

## Instalación

```
pip install -e .
```

## API

El paquete expone cuatro operaciones: `add`, `sub`, `mul` y `div`.

```python
from minicalc import add, div, mul, sub

add(2, 3)  # 5
div(9, 3)  # 3
```

`div` lanza `ValueError` si el divisor es `0`.

## Uso desde la línea de comandos

Además de la API de librería, minicalc incluye una interfaz de línea de comandos que reutiliza las mismas operaciones (`add`, `sub`, `mul`, `div`); no reimplementa la lógica ni añade dependencias (sólo se usa `argparse` de la librería estándar).

Requiere haber instalado el paquete antes (`pip install -e .`).

```
python -m minicalc.cli <operacion> <a> <b>
```

| Operación | Significado | Ejemplo |
|-----------|-------------|---------|
| `add` | suma | `python -m minicalc.cli add 2 3` → `5` |
| `sub` | resta | `python -m minicalc.cli sub 5 3` → `2` |
| `mul` | multiplicación | `python -m minicalc.cli mul 4 3` → `12` |
| `div` | división | `python -m minicalc.cli div 9 3` → `3` |

Los operandos se aceptan como números en coma flotante y los resultados enteros se imprimen sin decimales (`5`, no `5.0`); los resultados con parte decimal se imprimen tal cual (`3.5`).

```
$ python -m minicalc.cli add 2 3
5
$ python -m minicalc.cli div 7 2
3.5
$ python -m minicalc.cli div 1 0
error: el divisor no puede ser 0
```

Códigos de salida: `0` si la operación se completa, `1` en caso de división por cero (mensaje por stderr) y `2` en los errores de uso (operación no soportada, operando no numérico o número de argumentos incorrecto).

## Cambios

- Añadido: interfaz de línea de comandos `python -m minicalc.cli <operacion> <a> <b>` (`add`, `sub`, `mul`, `div`) en `minicalc/cli.py`, con 12 tests nuevos en `tests/test_cli.py`. Sin dependencias nuevas y sin cambios en las funciones existentes de la librería.
