import pytest

from minicalc import add, div, media, mul, sub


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


def test_media():
    assert media([1, 2, 3, 4]) == 2.5
    assert media([-1, 1]) == 0


def test_media_un_elemento():
    assert media([7]) == 7


def test_media_vacia():
    with pytest.raises(ValueError):
        media([])
