import pytest

from minicalc import add, div, mod, mul, pow, sub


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


def test_pow():
    assert pow(2, 3) == 8
    assert pow(-2, 3) == -8
    assert pow(2, 0) == 1


def test_mod():
    assert mod(7, 3) == 1
    assert mod(-7, 3) == 2
    assert mod(7, -3) == -2
    with pytest.raises(ValueError):
        mod(1, 0)


def test_pow_edge_cases():
    assert pow(5, 0) == 1
    assert pow(0, 5) == 0
    assert pow(0, 0) == 1
    assert pow(2, -1) == 0.5


def test_mod_edge_cases():
    assert mod(9, 3) == 0
    assert mod(0, 5) == 0
    assert mod(-1, 5) == 4
    assert mod(1, -5) == -4


def test_mod_zero_divisor_raises_value_error():
    # ZeroDivisionError no hereda de ValueError: si se colara, este test fallaría.
    with pytest.raises(ValueError):
        mod(5, 0)
    with pytest.raises(ValueError):
        mod(0, 0)
