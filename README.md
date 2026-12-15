minicalc: calculadora mínima de ejemplo para el E2E de equipos de DeepAgents (2026-12-15).

## `media(valores)`

Devuelve la media aritmética de un iterable de números: `media(valores)`.

```python
>>> from minicalc import media
>>> media([1, 2, 3, 4])
2.5
```

Lanza `ValueError` si `valores` está vacío:

```python
>>> media([])
Traceback (most recent call last):
    ...
ValueError: la lista de valores no puede estar vacía
```

