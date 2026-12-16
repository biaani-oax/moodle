"""Pruebas de PY4-R02. El fixture `mod` viene de ../conftest.py."""
def test_sobra(mod):
    assert mod.cambio(100, 63) == 37


def test_exacto(mod):
    assert mod.cambio(50, 50) == 0


def test_no_alcanza(mod):
    assert mod.cambio(20, 35) is None


def test_un_peso_menos(mod):
    assert mod.cambio(34, 35) is None
