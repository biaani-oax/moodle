"""Pruebas de PY4-R03. El fixture `mod` viene de ../conftest.py."""
def test_37(mod):
    assert mod.monedas(37) == [3, 1, 1, 0]


def test_8(mod):
    assert mod.monedas(8) == [0, 1, 1, 1]


def test_cero(mod):
    assert mod.monedas(0) == [0, 0, 0, 0]


def test_suma_correcta(mod):
    for n in range(0, 200):
        d10, d5, d2, d1 = mod.monedas(n)
        assert 10 * d10 + 5 * d5 + 2 * d2 + d1 == n
