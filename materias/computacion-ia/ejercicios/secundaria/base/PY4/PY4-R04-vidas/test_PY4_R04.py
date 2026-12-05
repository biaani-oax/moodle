"""Pruebas de PY4-R04. El fixture `mod` viene de ../conftest.py."""
def test_un_golpe(mod):
    assert mod.vidas_finales(3, 1, 0) == 2


def test_no_baja_de_cero(mod):
    assert mod.vidas_finales(1, 5, 0) == 0


def test_no_pasa_del_maximo(mod):
    assert mod.vidas_finales(2, 0, 4) == 3


def test_maximo_distinto(mod):
    assert mod.vidas_finales(2, 0, 4, maximo=5) == 5


def test_golpes_y_curas(mod):
    assert mod.vidas_finales(2, 2, 1) == 1
