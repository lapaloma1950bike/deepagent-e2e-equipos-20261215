from minicalc import div


def test_signed_quotients():
    assert div(-7, 2) == -3.5
    assert div(-7, -2) == 3.5
