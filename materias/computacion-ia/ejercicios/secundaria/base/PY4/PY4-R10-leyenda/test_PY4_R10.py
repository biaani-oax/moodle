"""Pruebas de PY4-R10. El fixture `mod` viene de ../conftest.py."""
import pytest


def test_clasico(mod):
    assert mod.dias_para_salir(10, 3, 1) == 5


def test_sale_el_primer_dia(mod):
    assert mod.dias_para_salir(3, 5, 1) == 1


def test_justo(mod):
    assert mod.dias_para_salir(6, 3, 2) == 4


@pytest.mark.parametrize("altura, sube, baja", [(30, 3, 2), (100, 7, 4), (5, 5, 0), (1, 2, 1)])
def test_contra_formula(mod, altura, sube, baja):
    if sube >= altura:
        esperado = 1
    else:
        esperado = -(-(altura - sube) // (sube - baja)) + 1
    assert mod.dias_para_salir(altura, sube, baja) == esperado
