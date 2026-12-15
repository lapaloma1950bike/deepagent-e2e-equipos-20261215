import pytest

from minicalc.cli import main


@pytest.mark.parametrize(
    ("operacion", "a", "b", "esperado"),
    [
        ("add", "2", "3", "5"),
        ("sub", "5", "3", "2"),
        ("mul", "6", "7", "42"),
        ("div", "9", "3", "3"),
        ("div", "7", "2", "3.5"),
    ],
)
def test_operacion_valida(capsys, operacion, a, b, esperado):
    assert main([operacion, a, b]) == 0
    capturado = capsys.readouterr()
    assert capturado.out == esperado + "\n"
    assert capturado.err == ""


def test_operacion_invalida(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["pow", "2", "3"])
    assert excinfo.value.code != 0
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert "invalid choice" in capturado.err


def test_argumento_no_numerico(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["add", "2", "tres"])
    assert excinfo.value.code != 0
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert "invalid float value" in capturado.err


@pytest.mark.parametrize("argv", [[], ["add"], ["add", "2"], ["add", "2", "3", "4"]])
def test_numero_de_argumentos_incorrecto(capsys, argv):
    with pytest.raises(SystemExit) as excinfo:
        main(argv)
    assert excinfo.value.code != 0
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert capturado.err != ""


def test_division_por_cero(capsys):
    assert main(["div", "1", "0"]) == 1
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert capturado.err == "error: el divisor no puede ser 0\n"
