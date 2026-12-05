"""Pruebas de PY4-R09. El fixture `mod` viene de ../conftest.py."""
import pytest


def test_cien(mod):
    assert mod.con_iva(100) == pytest.approx(116)


def test_centavos(mod):
    assert mod.con_iva(12.5) == pytest.approx(14.5)


def test_ticket(mod):
    assert mod.ticket([100, 12.5]) == pytest.approx(130.5)


def test_ticket_vacio(mod):
    assert mod.ticket([]) == 0


def test_ticket_usa_con_iva(mod, monkeypatch):
    llamadas = []
    original = mod.con_iva
    monkeypatch.setattr(mod, "con_iva", lambda p: llamadas.append(p) or original(p))
    mod.ticket([10, 20, 30])
    assert llamadas == [10, 20, 30], "ticket debe llamar a con_iva con cada precio"
