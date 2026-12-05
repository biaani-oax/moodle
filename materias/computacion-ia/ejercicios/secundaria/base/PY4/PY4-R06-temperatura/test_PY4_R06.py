"""Pruebas de PY4-R06. El fixture `mod` viene de ../conftest.py."""
import pytest


def test_hierve(mod):
    assert mod.c_a_f(100) == pytest.approx(212)


def test_menos_cuarenta(mod):
    assert mod.c_a_f(-40) == pytest.approx(-40)


def test_congela(mod):
    assert mod.f_a_c(32) == pytest.approx(0)


def test_ida_y_vuelta(mod):
    for c in (-10, 0, 21.5, 37, 1000):
        assert mod.f_a_c(mod.c_a_f(c)) == pytest.approx(c)
