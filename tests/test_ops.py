import pytest

from minicalc import add, div, factorial, mul, sub


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_sub():
    assert sub(5, 3) == 2
    assert sub(0, 4) == -4


def test_mul():
    assert mul(6, 7) == 42
    assert mul(-2, 3) == -6


def test_div():
    assert div(9, 3) == 3
    with pytest.raises(ValueError):
        div(1, 0)


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800


def test_factorial_negativo():
    with pytest.raises(ValueError):
        factorial(-1)
    with pytest.raises(ValueError):
        factorial(-10)
