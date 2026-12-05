"""Pruebas de PY4-R05. El fixture `mod` viene de ../conftest.py."""
import pytest


@pytest.mark.parametrize("anio, esperado", [
    (2024, True), (2026, False), (1900, False), (2000, True), (2100, False), (2400, True), (1996, True),
])
def test_bisiestos(mod, anio, esperado):
    assert mod.es_bisiesto(anio) is esperado
