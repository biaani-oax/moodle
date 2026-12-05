"""Pruebas de PY4-R01. El fixture `mod` viene de ../conftest.py."""
import pytest


def test_kilos_enteros(mod):
    assert mod.precio_total(2, 30) == 60


def test_medio_kilo(mod):
    assert mod.precio_total(1.5, 42) == pytest.approx(63.0)


def test_redondea_a_centavos(mod):
    assert mod.precio_total(0.25, 18.5) == pytest.approx(4.62)


def test_nada_cuesta_nada(mod):
    assert mod.precio_total(0, 99) == 0


def test_regresa_no_imprime(mod, capsys):
    valor = mod.precio_total(3, 10)
    assert valor == 30, "La función debe REGRESAR el valor (return), no solo imprimirlo"
    assert capsys.readouterr().out == "", "No uses print dentro de la función"
