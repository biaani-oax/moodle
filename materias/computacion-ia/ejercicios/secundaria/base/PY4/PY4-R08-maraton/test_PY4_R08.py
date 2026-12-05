"""Pruebas de PY4-R08. El fixture `mod` viene de ../conftest.py."""
def test_tres_horas(mod):
    assert mod.duracion(10, 23) == "3 h 50 min"


def test_cinco_horas(mod):
    assert mod.duracion(7, 45) == "5 h 15 min"


def test_ceros(mod):
    assert mod.duracion(1, 5) == "0 h 05 min"


def test_hora_exacta(mod):
    assert mod.duracion(4, 30) == "2 h 00 min"


def test_regresa_texto(mod):
    assert isinstance(mod.duracion(2, 20), str)
